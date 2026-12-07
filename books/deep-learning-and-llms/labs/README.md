# Labs

Every chapter in Parts I to VII has a lab. Its programs live in `labs/chNN/`, each with the
output it printed saved beside it. **The program is written and run before the words about
it** (`../GATES.md` §2).

## The one environment

`pyproject.toml` fixes the software versions for the whole book, and `uv.lock` holds the
exact version of every package. **A chapter that needs a new package adds it to
`pyproject.toml` and nowhere else.**

| | Fixed on 2026-12-07 |
|---|---|
| Machine | Apple M4, 16 GB, macOS 27.0 |
| Python | 3.15 (3.15.2 when measured) |
| NumPy | 2.5.5 |
| PyTorch | 2.15.0 |
| Matplotlib | 3.11.2 |

PyTorch uses the Apple graphics processor (`mps`). **It stores numbers in 32 bits and
refuses 64**: `torch.ones(3, dtype=torch.float64, device="mps")` is an error, measured on
this machine. `../TOC.md` chapters 13 and 19 are written around that.

```bash
cd labs
uv sync                                  # once: makes .venv from uv.lock
uv run python ch00-build-proof/plot.py   # run a program by hand
```

## Running a lab so that the book can use it

```bash
python3 tools/lab.py run    labs/ch01/fit.py      # run, save the output, record a fingerprint
python3 tools/lab.py embed  markdown/01-….md      # copy saved output into the chapter
python3 tools/lab.py status                       # every program: fresh or stale
```

`tools/lab.py` explains the layout of a lab folder, the `<!-- lab: … -->` comment a chapter
puts above a block, and the `result name: value` line a program prints for a figure the
prose will quote. `tools/verify-labs.py` and `tools/verify-code.py` fail when a program and
the book have drifted apart.

**Three rules a program follows** (`../GATES.md` §3.2):

- It sets a seed.
- A result from a trained model is printed as a range from several seeds, never one number.
- A line that states a count or a comparison computes it. It never carries a number typed
  from an earlier run.

## What is here

| Folder | What |
|---|---|
| `ch00-build-proof/` | One plot, made to prove that a picture a program saved reaches a page. `../markdown/_build-proof.md` is the page |

**No chapter's lab exists yet.** The two trials that were run before chapter 1 are in
`../docs/trials/`, not here, because they are evidence for the contents list and not labs
of the book.

## The data

**No licence has been checked.** `../TOC.md` lists every data set by chapter. Each must be
free to redistribute, or fetched by the reader from its publisher. Until that is settled,
**no data file is committed**.
