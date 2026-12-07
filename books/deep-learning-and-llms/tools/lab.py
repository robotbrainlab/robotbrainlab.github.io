#!/usr/bin/env python3
"""lab.py - run a lab program, save what it printed, and copy that into the chapter.

../GATES.md section 2 is the first rule of this book: the program before the words. A
number in the book is copied out of a program's saved output, never typed. This tool is
how it gets copied, and tools/verify-labs.py and tools/verify-code.py are how a later
change is caught (section 3.1).

    python3 tools/lab.py run    labs/ch01/fit.py          # run it, save output and record
    python3 tools/lab.py embed  markdown/01-what-....md   # copy saved output into the chapter
    python3 tools/lab.py status                           # every program: fresh or stale

HOW A LAB FOLDER IS LAID OUT

    labs/ch01/fit.py          a program. Run with `lab.py run`.
    labs/ch01/fit.out         what it printed. Written by `run`, never by hand.
    labs/ch01/line.pdf        a plot the program saved. Found by `run`, recorded.
    labs/ch01/MANIFEST.json   the record: a fingerprint of the program, of its output,
                              of each file it made, the versions, and how long it took.
    labs/ch12/digits.py       a helper other programs import. Its first lines hold the
                              comment  # lab-module  and it is never run by itself.

    A program that imports a helper says so, one line each, so a change to the helper
    makes the program stale too:
        # lab-depends: ../ch12/digits.py

WHAT `run` DOES, and why each part is there

  * It runs the program in the labs environment (labs/pyproject.toml), in the program's
    own folder.
  * It saves the program's standard output and NOTHING ELSE. In the finished book a
    setup command's message once sat at the top of a saved file and was pasted into a
    chapter as output (ledger entry 68). Messages on standard error go to the screen and
    are not saved.
  * A program that exits with an error saves nothing. A half-written output file is a
    figure nobody can trace.
  * It records every file the program made or changed, with a fingerprint.

HOW A CHAPTER USES SAVED OUTPUT

  A comment line, then a fenced block. The comment is not printed in the book.

      <!-- lab: ch01/fit.py -->
      ```text
      (anything - `embed` replaces it)
      ```

      <!-- lab: ch01/fit.py lines=3-9 -->       part of the output: lines 3 to 9

      <!-- lab-source: ch01/fit.py -->          the program itself, in a ```python block
      <!-- lab-source: ch01/fit.py lines=12-30 -->

  `embed` fills each block. tools/verify-code.py fails when a block and the saved file
  differ, so a program changed after the chapter was written cannot stay hidden.

HOW A PROGRAM REPORTS A RESULT THE PROSE WILL QUOTE (../GATES.md section 3.2)

  It prints a line in one of two forms:

      result final-loss: 0.0312                       one exact figure (deterministic)
      result test-accuracy: 0.9712 to 0.9756          a range, from several seeds

  The chapter quotes it as  [0.031]{.lab from="ch01/fit.py:final-loss"}  and
  tools/verify-labs.py checks the quoted figure against the saved line.

**After `run` or `embed`, read the prose beside every block again.** The saved block
changes and the paragraph beside it does not (ledger entry 63).
"""
import hashlib, json, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LABS = os.path.join(ROOT, "labs")
MANIFEST = "MANIFEST.json"
MARKER = re.compile(r"^<!--\s*(lab|lab-source):\s*(\S+?)(?:\s+lines=(\d+)-(\d+))?\s*-->\s*$")
RESULT = re.compile(r"^result ([A-Za-z][\w-]*): (-?[\d.]+(?:e-?\d+)?)"
                    r"(?: to (-?[\d.]+(?:e-?\d+)?))?\b", re.M)
IGNORED = {MANIFEST, "__pycache__", ".DS_Store"}


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def is_module(path):
    """A helper that other programs import. It says so in its first ten lines."""
    with open(path, encoding="utf-8") as fh:
        head = [next(fh, "") for _ in range(10)]
    return any(re.match(r"\s*#\s*lab-module\b", ln) for ln in head)


def depends(path):
    """The helpers a program declares, as absolute paths."""
    out = []
    for ln in open(path, encoding="utf-8"):
        m = re.match(r"\s*#\s*lab-depends:\s*(\S+)", ln)
        if m:
            out.append(os.path.normpath(os.path.join(os.path.dirname(path), m.group(1))))
    return out


def programs():
    """Every runnable program under labs/ch*/, sorted."""
    out = []
    for folder in sorted(os.listdir(LABS)) if os.path.isdir(LABS) else []:
        full = os.path.join(LABS, folder)
        if not (folder.startswith("ch") and os.path.isdir(full)):
            continue
        for name in sorted(os.listdir(full)):
            if name.endswith(".py") and not is_module(os.path.join(full, name)):
                out.append(os.path.join(full, name))
    return out


def pinned():
    """The versions labs/pyproject.toml fixes: {'numpy': '2.5.5', ...}."""
    text = open(os.path.join(LABS, "pyproject.toml"), encoding="utf-8").read()
    return dict(re.findall(r'"([A-Za-z0-9_-]+)==([^"]+)"', text))


def load_manifest(folder):
    path = os.path.join(folder, MANIFEST)
    if not os.path.exists(path):
        return {}
    return json.load(open(path, encoding="utf-8"))


def stale(program):
    """Why this program's saved output cannot be trusted. An empty list means fresh."""
    folder, name = os.path.split(program)
    entry = load_manifest(folder).get(name)
    if entry is None:
        return ["never run with `lab.py run` - there is no saved output on record"]
    why = []
    if sha(program) != entry["program"]:
        why.append("the program changed after its output was saved")
    declared = {os.path.relpath(d, folder) for d in depends(program)}
    if declared != set(entry["depends"]):
        why.append("its `# lab-depends:` lines changed after its output was saved")
    for rel, digest in entry["depends"].items():
        dep = os.path.normpath(os.path.join(folder, rel))
        if not os.path.exists(dep):
            why.append(f"a helper it depends on is gone: {rel}")
        elif sha(dep) != digest:
            why.append(f"a helper it depends on changed: {rel}")
    out = program[:-3] + ".out"
    if not os.path.exists(out):
        why.append("its saved output file is missing")
    elif sha(out) != entry["out"]:
        why.append("its saved output was edited by hand after the run")
    for rel, digest in entry["products"].items():
        made = os.path.join(folder, rel)
        if not os.path.exists(made):
            why.append(f"a file it made is missing: {rel}")
        elif sha(made) != digest:
            why.append(f"a file it made was changed after the run: {rel}")
    for pkg, version in pinned().items():
        if pkg in entry["versions"] and entry["versions"][pkg] != version:
            why.append(f"it ran on {pkg} {entry['versions'][pkg]}, and the book now "
                       f"fixes {pkg} {version}")
    return why


def snapshot(folder):
    return {n: sha(os.path.join(folder, n)) for n in os.listdir(folder)
            if n not in IGNORED and os.path.isfile(os.path.join(folder, n))}


def run(program):
    program = os.path.abspath(program)
    if not program.endswith(".py") or not os.path.exists(program):
        sys.exit(f"REFUSED: {program} is not a program")
    if os.path.commonpath([program, LABS]) != LABS:
        sys.exit(f"REFUSED: {program} is not under {LABS}")
    if is_module(program):
        sys.exit(f"REFUSED: {program} is marked `# lab-module`. It is imported, not run.")
    folder, name = os.path.split(program)
    for dep in depends(program):
        if not os.path.exists(dep):
            sys.exit(f"REFUSED: `# lab-depends:` names a file that does not exist: {dep}")
    before = snapshot(folder)
    started = time.time()
    # Standard output is captured. Standard error is left on the screen, so a warning or
    # a progress bar can never reach the saved file.
    done = subprocess.run(["uv", "run", "--project", LABS, "python", name],
                          cwd=folder, stdout=subprocess.PIPE)
    seconds = time.time() - started
    if done.returncode != 0:
        sys.exit(f"REFUSED: {name} exited {done.returncode}. Nothing was saved.")
    out_path = program[:-3] + ".out"
    with open(out_path, "wb") as fh:
        fh.write(done.stdout)
    after = snapshot(folder)
    skip = {name, os.path.basename(out_path)}
    products = {n: d for n, d in after.items()
                if n not in skip and before.get(n) != d and not n.endswith(".out")}
    # A file an earlier run made, and this run made again with the same bytes, is still
    # this program's product: keep what the last record named when it is unchanged.
    old = load_manifest(folder).get(name, {}).get("products", {})
    for n, d in old.items():
        if n in after and after[n] == d:
            products.setdefault(n, d)
    probe = subprocess.run(
        ["uv", "run", "--project", LABS, "python", "-c",
         "import sys, importlib.metadata as m\n"
         "print(sys.version.split()[0])\n"
         "for p in sys.argv[1:]:\n"
         "    try: print(p, m.version(p))\n"
         "    except Exception: pass\n", *sorted(pinned())],
        cwd=folder, stdout=subprocess.PIPE, text=True).stdout.split("\n")
    versions = {"python": probe[0]}
    for ln in probe[1:]:
        if ln.strip():
            pkg, ver = ln.split()
            versions[pkg] = ver
    manifest = load_manifest(folder)
    manifest[name] = {
        "program": sha(program),
        "depends": {os.path.relpath(d, folder): sha(d) for d in depends(program)},
        "out": sha(out_path),
        "products": dict(sorted(products.items())),
        "seconds": round(seconds, 1),
        "ran": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "versions": versions,
    }
    with open(os.path.join(folder, MANIFEST), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, sort_keys=True)
        fh.write("\n")
    lines = done.stdout.decode("utf-8", "replace").count("\n")
    print(f"ran {os.path.relpath(program, ROOT)} in {seconds:.1f} s")
    print(f"  saved {lines} line(s) of output -> {os.path.relpath(out_path, ROOT)}")
    for n in sorted(products):
        print(f"  it made {n}")
    wide = [ln for ln in done.stdout.decode("utf-8", "replace").split("\n") if len(ln) > 64]
    if wide:
        print(f"  NOTE: {len(wide)} output line(s) are wider than 64 characters. A text "
              f"block in the book cannot be; verify-render.py will fail it.")
    print("Now read the prose beside every block that shows this output (entry 63).")


def saved(kind, rel, a, b):
    """The text a marker stands for: saved output, or the program's own source."""
    program = os.path.join(LABS, rel)
    path = program if kind == "lab-source" else program[:-3] + ".out"
    if not os.path.exists(path):
        return None, path
    lines = open(path, encoding="utf-8").read().rstrip("\n").split("\n")
    if a is not None:
        if not (1 <= a <= b <= len(lines)):
            return None, f"{path} has {len(lines)} line(s); lines={a}-{b} is outside it"
        lines = lines[a - 1:b]
    return lines, path


def markers(path):
    """Every marker in a chapter: (marker line index, kind, rel, a, b, open, close).

    `open` and `close` are the indexes of the fence lines of the block the marker
    governs, or None when no fenced block follows it.
    """
    lines = open(path, encoding="utf-8").read().split("\n")
    out = []
    for i, ln in enumerate(lines):
        m = MARKER.match(ln.strip())
        if not m:
            continue
        kind, rel = m.group(1), m.group(2)
        a = int(m.group(3)) if m.group(3) else None
        b = int(m.group(4)) if m.group(4) else None
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines) and lines[j].lstrip().startswith("```"):
            k = j + 1
            while k < len(lines) and not lines[k].lstrip().startswith("```"):
                k += 1
            if k < len(lines):
                out.append((i, kind, rel, a, b, j, k))
                continue
        out.append((i, kind, rel, a, b, None, None))
    return lines, out


def embed(chapter):
    lines, found = markers(chapter)
    if not found:
        print(f"{os.path.basename(chapter)}: no `<!-- lab: ... -->` marker. Nothing to do.")
        return
    changed = 0
    # Last block first, so the earlier indexes stay true while lines are replaced.
    for i, kind, rel, a, b, start, end in reversed(found):
        if start is None:
            sys.exit(f"REFUSED: line {i + 1}: the marker is not followed by a fenced block")
        want = "python" if kind == "lab-source" else "text"
        lang = lines[start].lstrip()[3:].strip()
        if lang != want:
            sys.exit(f"REFUSED: line {start + 1}: a `{kind}` marker needs a ```{want} "
                     f"block, and this one is ```{lang}")
        if kind == "lab":
            why = stale(os.path.join(LABS, rel))
            if why:
                sys.exit(f"REFUSED: line {i + 1}: {rel} is stale - {why[0]}. "
                         f"Run `lab.py run labs/{rel}` first.")
        body, src = saved(kind, rel, a, b)
        if body is None:
            sys.exit(f"REFUSED: line {i + 1}: {src}")
        old = lines[start + 1:end]
        if old != body:
            lines[start + 1:end] = body
            changed += 1
            print(f"  line {i + 1}: {rel} - {len(old)} line(s) replaced by {len(body)}")
        else:
            print(f"  line {i + 1}: {rel} - already current")
    if changed:
        with open(chapter, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        print(f"\n{changed} block(s) changed in {os.path.basename(chapter)}.")
        print("NOW READ THE PROSE beside each one. The block changed; the sentences "
              "about it did not (entry 63).")
    else:
        print(f"\n{len(found)} block(s), all current. Nothing was written.")


def status():
    progs = programs()
    bad = 0
    for p in progs:
        why = stale(p)
        rel = os.path.relpath(p, LABS)
        if why:
            bad += 1
            print(f"  STALE  {rel}")
            for w in why:
                print(f"           {w}")
        else:
            secs = load_manifest(os.path.dirname(p))[os.path.basename(p)]["seconds"]
            print(f"  fresh  {rel}  ({secs} s)")
    print(f"\n{len(progs)} program(s), {bad} stale")
    sys.exit(1 if bad else 0)


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "run":
        run(sys.argv[2])
    elif len(sys.argv) == 3 and sys.argv[1] == "embed":
        embed(sys.argv[2])
    elif len(sys.argv) == 2 and sys.argv[1] == "status":
        status()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
