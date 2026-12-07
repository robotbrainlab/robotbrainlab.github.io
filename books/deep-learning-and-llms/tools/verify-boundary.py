#!/usr/bin/env python3
"""verify-boundary.py - the book names ten subjects it does not teach, and teaches none.

**This is the finished book's gate, turned round** (../GATES.md section 4). That book
forbade deep-learning theory and gated on it. This book TEACHES that theory, so nothing
on the old list is forbidden here. What is forbidden is narrow and ruled by name: the ten
short entries of decision 36, in ../TOC.md under "Short entries - all ten, ruled". Each
is its own field. Each gets one row in chapter 56 and is taught nowhere.

A gate is needed for the same reason the finished book needed one: the breach is always
plausible. A chapter on fine-tuning a published model reaches for "this is how a
diffusion model is tuned too"; a chapter on attention reaches for the vision
transformer. A writer adding one true sentence does not feel like a writer widening the
book, and decision 33 says the edge is not to be widened.

Three chapters are treated differently, and each for a reason in TOC.md:

  * Chapter 56 is exempt from everything. Its JOB is to name all ten.
  * Chapter 52 may say "reinforcement learning": TOC.md says it "teaches the part LLM
    training uses".
  * Chapter 26 may say "interpretability": TOC.md says it "shows its first step".

The last two, and any later one, live in tools/boundary-exemptions.tsv, keyed by chapter
and term, each with its reason. An undeclared hit fails the suite.

**What this gate cannot do.** It matches names. A chapter that teaches a variational
autoencoder without ever using the words passes it. The completeness review is told the
ten subjects and is what catches that.

Usage: python3 tools/verify-boundary.py [FILE ...]
"""
import csv, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# One group per row of TOC.md's "Short entries" table, in its order. Only names with no
# ordinary-English sense: "diffusion", "clustering" and "segmentation" alone are plain
# words a chapter may need ("the diffusion of a gradient" is not a breach), so each is
# listed only in the form that can mean nothing else. A gate that cries wolf is a gate
# nobody reads (ledger entry 18).
FORBIDDEN = [
    # 1. Generative modelling of images
    "autoencoder", "variational autoencoder", "VAE",
    "generative adversarial", "GAN", "normalizing flow", "normalising flow",
    "diffusion model", "denoising diffusion",
    # 2. Learning on graphs
    "graph neural network", "GNN",
    # 3. Reinforcement learning, as a field
    "reinforcement learning", "Q-learning", "policy gradient",
    # 4. Vision transformers
    "vision transformer", "ViT",
    # 5. Multimodal models
    "multimodal", "multi-modal",
    # 6. Object detection and image segmentation
    "object detection", "image segmentation", "semantic segmentation", "bounding box",
    # 7. Training across many machines
    "distributed training", "parameter server",
    # 8. Classical machine learning (deferred: decision 29)
    "decision tree", "random forest", "support vector machine", "SVM",
    "k-means", "k-nearest", "naive Bayes", "gradient boosting",
    # 9. Interpretability
    "interpretability", "saliency map",
    # 10. Self-supervised learning other than predicting a hidden or next token.
    # "self-supervised" itself is NOT listed: predicting the next token IS
    # self-supervised learning, chapters 28 and 39 may say so, and TOC.md excludes only
    # the other kinds.
    "contrastive learning", "SimCLR",
]

# Chapter 56, "What This Book Did Not Teach", names every one of them on purpose.
WHOLLY_EXEMPT = {"56"}


def exemptions():
    path = os.path.join(ROOT, "tools", "boundary-exemptions.tsv")
    allowed = {}
    with open(path, encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            allowed.setdefault(row["chapter"], set()).add(row["term"].lower())
    return allowed


def chapter_of(path):
    """A chapter's number, or an appendix's letter."""
    base = os.path.basename(path)
    m = re.match(r"(\d+)-", base)
    if m:
        return str(int(m.group(1)))
    m = re.match(r"([A-Z])-", base)
    return m.group(1) if m else "?"


def check(path, allowed):
    ch = chapter_of(path)
    if ch in WHOLLY_EXEMPT:
        return []
    ok = allowed.get(ch, set())
    out, fence = [], False
    for i, ln in enumerate(open(path, encoding="utf-8"), 1):
        if ln.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        for term in FORBIDDEN:
            if term.lower() in ok:
                continue
            # Short capitals (GAN, VAE, GNN, SVM, ViT) are matched with their case, so
            # "gan" inside a word or "vit" in "vital" can never fire. Everything else
            # ignores case. An optional plural is allowed after either.
            flags = 0 if term.isupper() or term == "ViT" else re.I
            if re.search(r"(?<![\w-])" + re.escape(term) + r"s?(?![\w-])", ln, flags):
                out.append((i, term, ln.strip()[:70]))
    return out


def main():
    allowed = exemptions()
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "markdown", "*.md")))
    files = [f for f in files if not os.path.basename(f).startswith("_")]
    if not files:
        print("VACUOUS - no Markdown to read. This gate checked NOTHING.")
        sys.exit(2)
    total = 0
    for f in files:
        for ln, term, txt in check(f, allowed):
            total += 1
            print(f"{os.path.basename(f)}:{ln}  one of the ten subjects this book does "
                  f"not teach: {term!r}\n      {txt}")
            print("      declare it in tools/boundary-exemptions.tsv with a reason, or cut it")
    print(f"\n{len(files)} file(s) read, {total} finding(s)")
    print("CLEAN - the edge of the book holds" if not total else "FAIL")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
