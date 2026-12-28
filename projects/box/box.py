"""A box for code that you do not trust. Linux only, Python 3.12 or newer, nothing to install.

It joins the pieces of part 5: namespaces, an own file tree, limits, Landlock and a system call filter.
Made for learning. All programs in it still share the kernel with you: for real strangers use a virtual machine."""
import ctypes, dataclasses, json, os, pathlib, platform, resource, selectors, signal, struct, subprocess, sys, time

libc = ctypes.CDLL(None, use_errno=True)
ARM = platform.machine() in ("aarch64", "arm64")
RDONLY, NOSUID, NODEV, NOEXEC, REMOUNT, BIND, REC, PRIVATE = 1, 2, 4, 8, 32, 4096, 16384, 1 << 18


def ok(result, what):
    if result == -1:
        n = ctypes.get_errno(); raise OSError(n, f"{what}: {os.strerror(n)}")
    return result


def mount(source, target, kind=None, flags=0, data=None):
    b = lambda s: None if s is None else str(s).encode()
    ok(libc.mount(b(source), b(target), b(kind), ctypes.c_ulong(flags), b(data)), f"mount {target}")


@dataclasses.dataclass
class Result:
    code: int
    output: str
    seconds: float
    ended: str          # "itself", "time" or "output"


# region: room
def new_room(work, root="/tmp"):
    """Build an own file tree: the programs of the system read-only, one folder to write in, nothing else."""
    mount(None, "/", flags=REC | PRIVATE)                               # nothing that we mount is seen outside
    source = os.open(work, os.O_PATH)                                   # hold the folder before the new tree covers it
    mount("room", root, "tmpfs", NOSUID | NODEV, "size=64m,mode=755")
    for d in ["usr", "etc", "proc", "dev", "tmp", "work", "old"]: os.mkdir(f"{root}/{d}")
    for name in ["bin", "sbin", "lib", "lib64"]:                        # on most systems these are links into /usr
        if os.path.islink(f"/{name}"): os.symlink(os.readlink(f"/{name}"), f"{root}/{name}")
        elif os.path.isdir(f"/{name}"): bind(f"/{name}", f"{root}/{name}", writable=False)
    bind("/usr", f"{root}/usr", writable=False)
    if os.path.isdir("/etc/alternatives"): bind("/etc/alternatives", f"{root}/etc/alternatives", writable=False)
    bind(f"/proc/self/fd/{source}", f"{root}/work", writable=True); os.close(source)
    for dev in ["null", "zero", "urandom"]:
        open(f"{root}/dev/{dev}", "w").close(); mount(f"/dev/{dev}", f"{root}/dev/{dev}", flags=BIND)
    mount("proc", f"{root}/proc", "proc", NOSUID | NODEV | NOEXEC)
    mount("tmp", f"{root}/tmp", "tmpfs", NOSUID | NODEV, "size=32m")
    pathlib.Path(f"{root}/etc/passwd").write_text("guest:x:0:0::/work:/bin/sh\n")
    ok(libc.syscall(41 if ARM else 155, f"{root}".encode(), f"{root}/old".encode()), "pivot_root")
    os.chdir("/"); ok(libc.umount2(b"/old", 2), "umount old root"); os.rmdir("/old")
    mount(None, "/", flags=REMOUNT | BIND | RDONLY | NOSUID | NODEV)
    os.chdir("/work")


def bind(source, target, writable):
    os.makedirs(target, exist_ok=True)
    mount(source, target, flags=BIND | REC)
    mount(None, target, flags=REMOUNT | BIND | NOSUID | NODEV | (0 if writable else RDONLY))
# endregion


# region: filter
#                x86-64, arm64: numbers of calls that ordinary programs do not need
FORBIDDEN = {"ptrace": (101, 117), "mount": (165, 40), "umount2": (166, 39), "pivot_root": (155, 41), "unshare": (272, 97), "setns": (308, 268),
             "bpf": (321, 280), "perf_event_open": (298, 241), "keyctl": (250, 219), "init_module": (175, 105), "finit_module": (313, 273),
             "kexec_load": (246, 104), "reboot": (169, 142), "swapon": (167, 224), "userfaultfd": (323, 282), "io_uring_setup": (425, 425)}


def filter_calls(forbidden=FORBIDDEN):
    """A small program that the kernel runs before each system call: forbidden ones get 'not permitted'."""
    ins = lambda code, k, yes=0, no=0: struct.pack("HBBI", code, yes, no, k)
    LOAD, EQUAL, BIGGER, ANY, RETURN = 0x20, 0x15, 0x35, 0x45, 0x06
    KILL, REFUSE, ALLOW = 0x80000000, 0x00050001, 0x7FFF0000            # REFUSE carries error number 1: not permitted
    numbers = [pair[ARM] for pair in forbidden.values()]
    program = [ins(LOAD, 4), ins(EQUAL, 0xC00000B7 if ARM else 0xC000003E, 1), ins(RETURN, KILL), ins(LOAD, 0)]
    program += [ins(BIGGER, 0x40000000, 0, 1), ins(RETURN, KILL)]       # the old x32 numbers would get round the list
    for n in numbers: program += [ins(EQUAL, n, 0, 1), ins(RETURN, REFUSE)]
    # new processes are fine, new namespaces are not: clone3 "does not exist", and clone is refused with such flags
    program += [ins(EQUAL, 435, 0, 1), ins(RETURN, 0x00050000 | 38), ins(EQUAL, 220 if ARM else 56, 0, 3),
                ins(LOAD, 16), ins(ANY, 0x7E020000, 0, 1), ins(RETURN, REFUSE), ins(RETURN, ALLOW)]
    code = ctypes.create_string_buffer(b"".join(program))
    head = ctypes.create_string_buffer(struct.pack("HxxxxxxP", len(program), ctypes.addressof(code)))
    ok(libc.prctl(38, 1, 0, 0, 0), "no new privileges")                  # from here on, no program can gain rights
    ok(libc.prctl(22, 2, head), "seccomp")
# endregion


# region: landlock
def lock_files(read=("/usr", "/lib", "/lib64", "/bin", "/etc", "/proc", "/dev"), write=("/work", "/tmp", "/dev/null")):
    """A second wall for files: even if the room had a hole, only these places can be used. Returns False on old kernels."""
    version = libc.syscall(444, None, 0, 1)
    if version < 1: return False
    everything = {1: (1 << 13) - 1, 2: (1 << 14) - 1}.get(version, (1 << 15) - 1)
    reading = 1 | 1 << 2 | 1 << 3                                        # run, read a file, list a folder
    on_files = 1 | 1 << 1 | 1 << 2 | 1 << 14                             # what makes sense for a single file
    rules = ok(libc.syscall(444, struct.pack("Q", everything), 8, 0), "landlock")
    for paths, rights in ((["/"], 1 << 3), (read, reading), (write, everything)):   # names may be listed everywhere
        for p in paths:
            if not os.path.exists(p): continue
            fd = os.open(p, os.O_PATH | os.O_CLOEXEC)
            allowed = rights & everything & (-1 if os.path.isdir(p) else on_files)
            ok(libc.syscall(445, rules, 1, struct.pack("=Qi", allowed, fd), 0), f"rule {p}"); os.close(fd)
    ok(libc.prctl(38, 1, 0, 0, 0), "no new privileges")
    ok(libc.syscall(446, rules, 0), "landlock on"); os.close(rules)
    return True
# endregion


def drop_rights():
    """The program calls itself root in its small world. Take away the special powers that belong to this name."""
    for right in range(64): libc.prctl(24, right, 0, 0, 0)               # may never come back when a program starts
    ok(libc.capset(struct.pack("Ii", 0x20080522, 0), bytes(24)), "drop rights")


# region: watch
def watch(worker, processes, memory_mb):
    """Process number 1 in the box: collects ended children and counts what all others use together."""
    page = os.sysconf("SC_PAGE_SIZE")
    while True:
        pid, status = os.waitpid(-1, os.WNOHANG)
        if pid == worker: return os.waitstatus_to_exitcode(status)       # when number 1 ends, the kernel ends all the others
        if pid: continue
        others, pages = [p for p in os.listdir("/proc") if p.isdigit() and p != "1"], 0
        for p in others:
            try: pages += int(pathlib.Path(f"/proc/{p}/statm").read_text().split()[1])
            except (OSError, IndexError): pass                           # has just ended
        for what, used, limit in (("processes", len(others), processes), ("MB of memory", pages * page >> 20, memory_mb)):
            if used > limit: os.write(1, f"\n[box: {used} {what}, allowed are {limit}]\n".encode()); return 137
        time.sleep(0.02)
# endregion


# region: run
def run(command, work, seconds=10, memory_mb=512, processes=32, output=20_000):
    """Run a command in a fresh box. Only the folder `work` can be changed. No network, no keys, no other processes."""
    plan = json.dumps([command, os.path.realpath(work), seconds, memory_mb, processes])
    start = time.monotonic()                                             # a fresh, empty Python builds the box: nothing of ours is in its memory
    helper = subprocess.Popen([sys.executable, "-I", "-B", __file__, "--inside", plan], env={}, start_new_session=True,
                              stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text, ended = b"", "itself"
    with selectors.DefaultSelector() as s:
        s.register(helper.stdout, selectors.EVENT_READ)
        while True:
            left = seconds - (time.monotonic() - start)
            if left <= 0: ended = "time"; break
            if s.select(left):
                piece = os.read(helper.stdout.fileno(), 65536)
                if not piece: break
                text += piece
                if len(text) > output: ended = "output"; break
    if ended != "itself":
        try: os.killpg(helper.pid, signal.SIGKILL)
        except ProcessLookupError: pass
    helper.stdout.close(); code = helper.wait()
    return Result(code, text[:output].decode(errors="replace"), round(time.monotonic() - start, 2), ended)
# endregion


# region: inside
def inside(command, work, seconds, memory_mb, processes):
    uid, gid = os.getuid(), os.getgid()
    os.unshare(os.CLONE_NEWUSER | os.CLONE_NEWNS | os.CLONE_NEWPID | os.CLONE_NEWNET | os.CLONE_NEWIPC | os.CLONE_NEWUTS)
    for name, text in (("setgroups", "deny"), ("uid_map", f"0 {uid} 1"), ("gid_map", f"0 {gid} 1")):
        pathlib.Path(f"/proc/self/{name}").write_text(text)
    first = os.fork()                                                    # the first process of the new world, number 1
    if first: return os.waitstatus_to_exitcode(os.waitpid(first, 0)[1]) & 255
    libc.prctl(1, signal.SIGKILL)                                        # if the helper dies, everything in the box dies
    new_room(work); ok(libc.sethostname(b"box", 3), "name")
    for what, limit in ((resource.RLIMIT_AS, memory_mb << 20), (resource.RLIMIT_CPU, seconds + 1), (resource.RLIMIT_FSIZE, 50 << 20),
                        (resource.RLIMIT_NOFILE, 128), (resource.RLIMIT_CORE, 0)):
        resource.setrlimit(what, (limit, limit))
    lock_files(); filter_calls()
    worker = os.fork()
    if worker == 0:
        try:
            os.closerange(3, 256); drop_rights()
            os.execve(command[0], command, {"PATH": "/usr/bin:/bin", "HOME": "/work", "LANG": "C.UTF-8"})
        except OSError as e: os.write(1, f"cannot start {command[0]}: {e.strerror}\n".encode())
        finally: os._exit(127)
    code = watch(worker, processes, memory_mb)
    return code & 255 if code >= 0 else 128 - code
# endregion


if __name__ == "__main__":
    if sys.argv[1:2] == ["--inside"]:
        try: os._exit(inside(*json.loads(sys.argv[2])))
        except BaseException as e: os.write(1, f"the box could not be built: {e}\n".encode()); os._exit(125)
    if len(sys.argv) < 3: sys.exit("use: python3 box.py FOLDER COMMAND [ARGUMENTS]")
    r = run(sys.argv[2:], sys.argv[1]); print(r.output, end=""); print(f"[exit {r.code}, {r.seconds} s, ended by {r.ended}]")
