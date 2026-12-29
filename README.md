# Around the Model

A course from zero on AI systems, AI agents, harness engineering, sandboxes, model
deployment, sovereign AI and what is likely to matter in 2027. It is a plain static
site: no server, no tracking, and nothing to install to build it except Node.

- 5 opening pages, 162 lessons in seven parts, four small projects with tests
- a pattern finder, a dated numbers sheet, calculators, a glossary, review questions
  and a page with all sources
- every example that shows an output was really run

Where a lesson needs a language model, a small stand-in program plays its part, and
the page says so. So everything runs without a key and without paying. Figures from
such examples are never results of a real model.

The attacks in it are small, work only on the example beside them, and are there to
show why a wall is needed. Try such things only on your own systems, or with written
permission.

## Look at it

```sh
node tools/build.mjs
```

Then open `dist/index.html` in a browser. Node 20 or newer is enough.

`node tools/build.mjs --single` also writes `dist-single/index.html`, the whole
course in one file that you can send or keep offline.

## Put it on GitHub Pages

1. Make a repository on GitHub. On a free plan it has to be public.
2. In the repository, open **Settings**, then **Pages**, and set **Source** to **GitHub Actions**.
3. Push this folder to the `main` branch:

   ```sh
   git init -b main
   git add .
   git commit -m "Add the course"
   git remote add origin https://github.com/YOUR-NAME/YOUR-REPOSITORY.git
   git push -u origin main
   ```

The workflow in `.github/workflows/deploy.yml` builds the site and publishes it at
`https://YOUR-NAME.github.io/YOUR-REPOSITORY/`. Every later push updates it.
All links are relative, so it works under any repository name and any domain.

**Anyone on the internet can open a GitHub Pages site**, also when its repository
is private. (Only GitHub Enterprise Cloud can limit who sees one.)

## Change a lesson

| Folder | What is in it |
| --- | --- |
| `content/` | The lessons, in Markdown |
| `projects/standin` | The program that plays the model |
| `projects/harness` | A small agent harness |
| `projects/box` | A sandbox for Linux with a guarded door to the network |
| `projects/robot` | A tiny robot world |
| `assets/` | Style (base.css, look.css), script and fonts |
| `tools/look.mjs` | The look of this course: title pictures, home sections, chapter pages |
| `tools/` | The build, the drawing tool and the checker |
| `verified/` | What every example really printed |

The order of the lessons is in `tools/course.mjs`.

A code block says what must happen to it:

- `python run`: runs, and its output is shown
- `python error=KeyError`: must stop with exactly this error
- `sh run`: each line that starts with `$ ` is run
- `python plain`, `sh plain`: not run. The page says so, unless it comes from `projects/`
- extra words: `use=box` (runs beside the files of `projects/box`), `pkg` (needs the
  package `mcp`), `unsafe` (wrong on purpose), `vary` (prints something different each time)

After you change an example, run the checker, then the build:

```sh
python3 -m venv .venv && .venv/bin/pip install mcp
COURSE_PYTHON=$PWD/.venv/bin/python node tools/verify.mjs              # what changed
COURSE_PYTHON=$PWD/.venv/bin/python node tools/verify.mjs --projects   # also the projects' tests
COURSE_PYTHON=$PWD/.venv/bin/python node tools/verify.mjs --all        # everything again
node tools/build.mjs
```

The build stops if an example was not run, or if a link inside the site is broken.
The recorded results come from Python 3.13 on Linux. The lessons on sandboxes use
features of the Linux kernel, so on a Mac their examples need a Linux container or
virtual machine; the lessons explain how.

## Facts get old

Models, prices, products and laws are as of 27 and 28 December 2026. Key claims have a
source and a label: documented, reported, assessed or forecast. The page "Sources"
lists them all, and "Numbers sheet" collects what changes fastest.

See `LICENSES.md` for the fonts and libraries.
