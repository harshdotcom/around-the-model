---
title: "Namespaces: its own small world"
lead: The best way to protect a file is that the program does not know it exists. Linux can give each program its own view of the computer.
---
## Another pair of glasses

A **namespace** changes what a process **sees**, not what it may do. There are eight kinds in Linux. ([man page](https://man7.org/linux/man-pages/man7/namespaces.7.html)) [[documented]] The important ones:

| Kind | Own view of |
|---|---|
| **mount** | The file tree |
| **PID** | Processes: "I am number 1, and there is nobody else" |
| **network** | Network cards, addresses, doors |
| **user** | Who I am: "root" inside, nobody special outside |
| **UTS**, **IPC** | Computer name, shared memory |

```sketch w=600 h=210 alt="The same computer seen from outside with 200 processes and all files, and seen from inside with one process, an empty network and a small file tree."
box(14,24,250,170,'',{c:'soft'}); text(26,46,'from outside',{size:18,c:'soft'}); text(26,76,'process 4711 of 200',{size:16}); text(26,100,'user 1000',{size:16}); text(26,124,'network: eth0',{size:16}); text(26,148,'/home, /etc, /var ...',{size:16}); box(330,24,250,170,'',{c:'ok',sw:3}); text(342,46,'from inside',{size:18,c:'ok'}); text(342,76,'process 1 of 1',{size:16}); text(342,100,'"root", but only here',{size:16}); text(342,124,'network: none',{size:16}); text(342,148,'/usr, /work, /tmp',{size:16}); arrow([268,110],[326,110],{both:true,c:'dim'}); text(297,98,'same',{size:14.5,c:'soft',anchor:'middle'})
```

## Try it with one command

`unshare` starts a program with new namespaces.

```sh run vary
$ ps -e --no-headers | wc -l
$ unshare --user --map-root-user --pid --fork --mount-proc ps -e --no-headers
$ ls /sys/class/net | wc -l
$ unshare --user --map-root-user --net cat /proc/net/dev | tail -n +3 | wc -l
$ unshare --user --map-root-user --net python3 -c "import socket; socket.create_connection(('1.1.1.1', 443), 2)" 2>&1 | tail -1
```

Read the result line by line. Outside there are many processes. Inside there is only one, and it has number 1. The new network has a single, switched-off card for itself. And the attempt to get out ends with "Network is unreachable", not because it is forbidden, but because **there is no road**.

This is the strongest form of protection. No list of forbidden addresses that can be got round.

## The user namespace

`--map-root-user` sounds dangerous: root! But look:

```sh run vary
$ unshare --user --map-root-user sh -c 'id -u; cat /proc/self/uid_map'
```

Inside, the program is number 0, "root". The table says: 0 inside is a certain user outside. It may set up **its own** small world (mount things, name its computer), but outside it has exactly the rights of the user who started it.

This is a door for attackers too: with a user namespace, an ordinary program reaches parts of the kernel that were formerly only for administrators. Therefore some systems (such as newer Ubuntu versions) restrict it, and a good sandbox forbids its guest to create **further** namespaces.

## In Python

Since version 3.12, Python can do it directly:

```python run type
import os, socket

def child():
    os.unshare(os.CLONE_NEWUSER | os.CLONE_NEWNET | os.CLONE_NEWUTS)
    print("network cards inside:", [name for _, name in socket.if_nameindex()])
    try: socket.create_connection(("1.1.1.1", 443), 2)
    except OSError as e: print("out into the internet:", e.strerror)

pid = os.fork()                      # unshare changes THIS process, so do it in a child
if pid == 0:
    child(); os.sys.stdout.flush(); os._exit(0)
os.waitpid(pid, 0)
print("network cards outside:", len(socket.if_nameindex()) > 1 and "several")
```

::: predict Two programs run in different PID namespaces, but in the same mount namespace. Is a file `/home/you/key.txt` safe?
---
No. They do not see each other as processes, but both see the same files. **Each** view has to be separated individually. A forgotten one is an open door. This is why nobody builds this by hand for real use, but takes finished tools.
:::

::: exercise What is missing?
You start a program with its own user, PID and network namespace. What can it still do that you do not want?
---
Read all your files (mount is missing). Fill the disk, use up memory and processors ([limits](@resource-limits) are missing). Ask the kernel for unusual things ([call filter](@syscall-filter) is missing). See your keys in the environment variables. We add all of this now, one after the other.
:::

::: quiz What do namespaces do?
- [x] They change what a process can see
- [ ] They limit how much memory it uses
- [ ] They encrypt its files
---
See is the first question. Use, ask and go are still to come.
:::

::: recap
- An own view of files, processes, network, users.
- What does not exist does not need to be forbidden.
- "Root" inside is an ordinary user outside.
- Every kind has to be separated individually.
:::
