---
title: Building your own container
lead: A container is not a thing. The kernel does not know the word. It is a process with namespaces, limits and its own file tree. You now have all the parts.
---
## The recipe

1. New **namespaces**: files, processes, network, user.
2. An own **file tree**: programs read-only, one folder to write in, everything else is missing.
3. **Limits**: memory, time, processes.
4. **Filter**: Landlock and seccomp.
5. An empty **environment**: no variables, no open files from outside.
6. Start the foreign program.
7. Afterwards, **throw everything away**.

```sketch w=600 h=200 alt="Layers around a program, from outside to inside: namespaces, own file tree, limits, filters, empty environment."
[['namespaces','ref',10,10,440,180],['own file tree','own',34,34,392,132],['limits, filters','ok',58,58,344,84],['foreign program, no keys','heap',82,86,296,46]].forEach(([t,c,x,y,w,h],i)=>{box(x,y,w,h,i==3?t:'',{c,fill:i==3?c:undefined,tc:'ink',size:18}); if(i<3) text(x+10,y+18,t,{size:15,c})}); text(466,60,'afterwards:',{size:17,c:'mut'}); text(466,84,'all gone,',{size:17,c:'mut'}); text(466,108,'except /work',{size:17,c:'mut'})
```

## The room

Step 2 is new. The whole file tree is replaced: first build a new one in memory, then swap (`pivot_root`), then let go of the old one. After that, there is **no path** any more that leads to your files.

```python plain src=box/box.py region=room
```

"Bind" means: the same folder becomes visible in a second place. `/usr` appears in the new tree, but read-only. `/work` is your real work folder. If you leave out a line here, it does not exist inside.

## Everything together

```python plain src=box/box.py region=inside
```

Follow the steps: this helper program creates the new world. Its child is **number 1** in it and builds the room. And only the child of number 1 is the foreign program. The helper itself was started from outside with an **empty environment**, so not even the memory of number 1 contains anything of yours.

## Look around

```python run use=box
import pathlib
from box import run

pathlib.Path("job").mkdir()
show = lambda title, r: print(f"--- {title} [exit {r.code}, ended by {r.ended}]\n{r.output.strip()[-300:]}")

show("the world inside", run(["/bin/sh", "-c", "hostname; id -un; ls /; ls /work | wc -l; env"], "job"))
show("processes", run(["/bin/sh", "-c", "echo I am number $$; ls /proc | grep -c '^[0-9]'"], "job"))
show("a visit to your home", run(["/bin/ls", "/home"], "job"))
show("changing a program", run(["/bin/sh", "-c", "echo x > /usr/bin/ls"], "job"))
show("a result", run(["/bin/sh", "-c", "echo 42 > /work/answer.txt; echo saved"], "job"))
print("outside:", pathlib.Path("job/answer.txt").read_text().strip())
```

`/home` does not exist. Not "forbidden". It is simply not there.

## Is that Docker now?

In its core, yes. Docker adds: **images** (a packed file tree with everything that a program needs), a network with address translation, cgroups, and years of experience with special cases. In a study of 2026, a complete Docker start took about 570 milliseconds, of which creating the namespaces took only 8 to 10. ([Measurement](https://arxiv.org/abs/2602.15214)) [[reported]] The rest is preparing files and administration. This is why your little box starts so quickly.

::: predict Your box and Docker both have a big weakness in common. Which?
---
The kernel. All programs in all containers go to the **same** counter. A bug there, and the wall is gone. For code of strangers, one therefore puts a virtual machine around it. ([Isolation ladder](@isolation-ladder))
:::

::: trap Three openings that destroy everything
`--privileged` switches off almost all walls. Passing in `/var/run/docker.sock` allows the guest to start new containers **with your disk inside**, so it is the same as administrator. And a home folder passed in "because it is practical" is no box at all. If you find one of these three in instructions for an agent, stop.
:::

::: exercise Break your box
Try five attacks from inside, and write down beforehand what you expect: (1) read `/proc/1/environ`, (2) fill `/tmp` with 1 GB, (3) end process 1, (4) create a link in `/work` to `/etc/passwd`, (5) change the time.
---
(1) Not permitted. And even if it were, that environment is empty. An earlier version of this box started number 1 directly from the harness, with all its variables. The kernel would have refused, but why rely on one wall? (2) "No space left": the store in memory has 32 MB. (3) Signals to number 1 from inside have no effect as a rule. (4) Works, and inside it points into the box. But if **your harness outside** later follows this link, it reads **your** file. ([What is not solved](@not-solved)) (5) Not permitted.
:::

::: quiz What is a container, seen from the kernel?
- [ ] A small virtual machine
- [x] An ordinary process with other glasses, limits and filters
- [ ] A special file format
---
From outside, you see it in your process list like any other.
:::

::: recap
- Namespaces, file tree, limits, filters, empty environment.
- What is not passed in does not exist inside.
- Docker is the same in comfortable.
- `--privileged`, the Docker socket, the home folder: three big holes.
:::
