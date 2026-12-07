#!/usr/bin/env python3
"""verify-inputs.py - nothing is used before the book has taught it.

This book's reader has school algebra and nothing above it (decision 38). ../TOC.md
states the rule: "no chapter may use a piece of mathematics that no earlier row names."
Two reviews found that rule broken in the contents list itself, so it has a gate
(../GATES.md section 3.5).

It does three things. The first is a hint list. The second and third are verdicts, and
each exits 1 on a hit.

  1. NEW TERMS (a hint list). Every backticked or bolded term that appears in THIS
     chapter and in no earlier one. A chapter introducing a term is normal, and most hits
     are that. Triage each, and declare the count in the record.

  2. JARGON (a verdict). This is the finished book's check, with a list made for this
     book. A term from JARGON below, used in prose, neither bolded nor defined here, and
     never printed in an earlier chapter. The reader was assumed to know a word the book
     never gave them.

  3. MATHEMATICS AND SYMBOLS (a verdict, and new for this book). ../LEDGER-TAUGHT.md holds
     one table for the whole book: every piece of mathematics and every symbol, with the
     chapter that introduces it. A chapter with a SMALLER number that uses the word in
     its prose, or the LaTeX command in its mathematics, fails. This also covers
     notation, which the finished book's audit found uneven and no gate watched.

     One exemption: a paragraph that names the owning chapter ("chapter 7 gives the
     formula") is pointing forward, not using the thing. It passes.

**What none of this can see.** A word with an ordinary English meaning - mean, function,
slope, rank, normal - cannot be told from plain prose by a program, so none is listed. And
a piece of mathematics used WITHOUT its name or its command (a derivative written as a
table of differences and called nothing) passes. The completeness review is told to name
anything the chapter uses that the ledger does not show an earlier chapter giving
(../GATES.md section 5, point 3).

Usage: python3 tools/verify-inputs.py <chapter.md>
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "LEDGER-TAUGHT.md")
TOKEN = re.compile(r"`([^`\n]{2,40})`")
BOLD  = re.compile(r"\*\*([^*\n]{2,40})\*\*")

# ---------------------------------------------------------------- the jargon list
# CURATED, never derived. The finished book's first version built its vocabulary by
# splitting TOC.md on word boundaries and flagged "combine", "choice" and "pair": 30 false
# alarms on one chapter (ledger entry 18). A term belongs here only if a reader could NOT
# guess it from plain English and the book teaches it somewhere. The comment names the
# chapter that owns each group, so an early use can be told from a mistake.
#
# Deliberately absent, because each doubles as plain English: "loss", "weight", "bias",
# "layer", "batch", "attention", "head", "mask", "block", "temperature", "momentum",
# "depth", "seed", "model", "token", "parameter". The completeness review catches those.
JARGON = [
    # Part I
    "gradient descent", "learning rate",                    # ch 2
    "ReLU", "activation function",                          # ch 5
    "forward pass", "hidden layer",                         # ch 6
    "backpropagation", "backward pass",                     # ch 7
    "autograd",                                             # ch 8
    "logit",                                                # ch 9
    "stochastic gradient descent", "SGD", "epoch", "minibatch", "mini-batch",   # ch 12
    "tensor", "data loader",                                # ch 13
    # Part II
    "overfitting", "underfitting", "validation set", "test set",   # ch 14
    "weight decay", "dropout", "early stopping", "data augmentation",   # ch 15
    "Adam", "AdamW", "warm-up", "warmup",                   # ch 17
    "saddle point", "local minimum",                        # ch 18
    "overflow", "underflow", "float32", "float64",          # ch 19
    "batch normalisation", "layer normalisation",           # ch 20
    "skip connection", "residual connection",               # ch 21
    # Part III
    "convolution", "feature map", "stride", "inductive bias",   # ch 23
    "pooling", "receptive field",                           # ch 24
    "residual block",                                       # ch 25
    "fine-tuning", "fine-tune",                             # ch 26
    # Part IV
    "tokenizer", "tokeniser", "byte-pair",                  # ch 27
    "language model", "bigram",                             # ch 28
    "embedding",                                            # ch 29
    "recurrent network", "hidden state",                    # ch 31
    "LSTM", "GRU",                                          # ch 32
    "encoder", "decoder",                                   # ch 33
    # Part V
    "self-attention", "causal mask",                        # ch 35
    "positional encoding", "rotary",                        # ch 36
    "residual stream",                                      # ch 37
    "cross-attention",                                      # ch 39
    # Part VI
    "pretraining", "pretrain",                              # ch 41
    "scaling law",                                          # ch 43
    "mixture-of-experts",                                   # ch 44
    "top-k", "top-p", "beam search",                        # ch 45
    "key-value cache", "KV cache",                          # ch 46
    "speculative decoding",                                 # ch 47
    "quantisation", "quantization",                         # ch 48
    # Part VII
    "LoRA",                                                 # ch 51
    "reward model",                                         # ch 52
    "distillation",                                         # ch 53
    "in-context learning",                                  # ch 55
]
ALLOW = set()   # a term used early on purpose; argue the case in the chapter's record


def terms(path):
    text = open(path, encoding="utf-8").read()
    out = {m.group(1).strip() for m in TOKEN.finditer(text)}
    out |= {m.group(1).strip() for m in BOLD.finditer(text)}
    return out


def unescape(s):
    r"""Drop Markdown backslash-escapes before matching, so `pass\^k` and `pass^k` agree."""
    return re.sub(r"\\([^A-Za-z0-9])", r"\1", s)


def used_bare(path, vocab, earlier_text):
    """Vocabulary used in prose, never bolded here, never printed before."""
    text = unescape(open(path, encoding="utf-8").read())
    defined = {unescape(t).lower() for t in terms(path)}
    hits = []
    for term in sorted(vocab):
        if term in ALLOW:
            continue
        pat = re.compile(r"(?<![\w-])" + re.escape(term) + r"(s|es)?(?![\w-])", re.I)
        if not pat.search(text):
            continue
        if any(term.lower() in d for d in defined):
            continue                       # the chapter introduces it properly
        if pat.search(earlier_text):
            continue                       # the reader has met it
        hits.append(term)
    return hits


# ---------------------------------------------------------------- the ledger table
def ledger_rows():
    """(chapter, what, [words], [commands]) for every row of the ledger's table.

    The table is the one under `## Mathematics and symbols`. A row whose first cell is
    not a number is the header or the rule line and is skipped.
    """
    if not os.path.exists(LEDGER):
        return None
    text = open(LEDGER, encoding="utf-8").read()
    m = re.search(r"^## Mathematics and symbols\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        return None
    rows = []
    for line in m.group(1).splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 4 or not cells[0].isdigit():
            continue
        words = [w.strip() for w in cells[2].split(";") if w.strip()]
        cmds = re.findall(r"`([^`]+)`", cells[3])
        rows.append((int(cells[0]), cells[1], words, cmds))
    return rows


def split_chapter(path):
    """The chapter as paragraphs: (first line number, prose text, maths text).

    Prose is everything outside a code fence, with inline code and inline maths taken
    out. Maths is the inside of every `\\(...\\)`{=latex} span and every ```{=latex}
    fence. A ```python or ```text fence is neither: `np.log` in a program is not the
    book using a logarithm on the reader.
    """
    paras, cur, start, fence, latex = [], [], 0, False, False
    lines = open(path, encoding="utf-8").read().split("\n")

    def flush():
        if cur:
            raw = "\n".join(t for _k, t in cur)
            maths = "\n".join(t for k, t in cur if k == "m")
            prose_lines = "\n".join(t for k, t in cur if k == "p")
            maths += "\n" + "\n".join(re.findall(r"`\\\((.+?)\\\)`\{=latex\}", prose_lines))
            prose = re.sub(r"`[^`\n]*`(\{=latex\})?", " ", prose_lines)
            paras.append((start, prose, maths, raw))

    for i, ln in enumerate(lines, 1):
        st = ln.lstrip()
        if st.startswith("```"):
            if not fence:
                fence, latex = True, st[3:].strip().startswith("{=latex}")
                if not latex:          # a program or its output ends the paragraph
                    flush(); cur = []
            else:
                fence, latex = False, False
            continue
        if fence:
            if latex:
                if not cur:
                    start = i
                cur.append(("m", ln))
            continue
        if not ln.strip():
            flush(); cur = []
            continue
        if not cur:
            start = i
        cur.append(("p", ln))
    flush()
    return paras


def used_early(path, n, rows):
    """Ledger items owned by a LATER chapter that this chapter uses."""
    hits = []
    for start, prose, maths, raw in split_chapter(path):
        for owner, what, words, cmds in rows:
            if owner <= n:
                continue
            # Pointing forward is not using: "chapter 7 gives the formula".
            if re.search(rf"\bchapters?\s+{owner}\b", raw, re.I):
                continue
            for w in words:
                if re.search(r"(?<![\w-])" + re.escape(w) + r"(s|es)?(?![\w-])", prose, re.I):
                    hits.append((start, owner, what, f"the word {w!r}"))
            for c in cmds:
                if c in maths:
                    hits.append((start, owner, what, f"the command {c}"))
    return hits


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    m = re.match(r"(\d+)-", os.path.basename(path))
    if not m:
        sys.exit(f"{path} is not a numbered chapter")
    n = int(m.group(1))
    earlier = sorted(f for f in glob.glob(os.path.join(ROOT, "markdown", "*.md"))
                     if re.match(r"(\d+)-", os.path.basename(f))
                     and int(re.match(r"(\d+)-", os.path.basename(f)).group(1)) < n)
    seen = set()
    for f in earlier:
        seen |= terms(f)
    new = sorted(terms(path) - seen)
    for t in new:
        print(f"  {t}")
    print(f"\nnew-terms: {len(new)}  (earlier chapters read: {len(earlier)})")
    print("Triage each: introduced here on purpose, or built on without ever being given?")

    fail = False
    earlier_text = "".join(open(f, encoding="utf-8").read() for f in earlier)
    bare = used_bare(path, set(JARGON), earlier_text)
    print()
    if bare:
        for b in bare:
            print(f"  BARE  {b!r} - used in prose, not defined here, not printed earlier")
        print(f"\nbare-terms: {len(bare)}  FAIL")
        print("Give the term plainly where you use it, or use words the reader already has.")
        fail = True
    else:
        print(f"bare-terms: 0  CLEAN - no jargon used before the book gives it "
              f"({len(JARGON)} terms looked for)")

    rows = ledger_rows()
    print()
    if not rows:
        # A gate must prove it read something (../GATES.md section 1).
        print(f"EARLY  no table read from {LEDGER} - this check read NOTHING  FAIL")
        sys.exit(1)
    early = used_early(path, n, rows)
    if early:
        for start, owner, what, how in early:
            print(f"  EARLY  line {start}: {how} - chapter {owner} introduces "
                  f"\"{what}\", and this is chapter {n}")
        print(f"\nused-early: {len(early)}  FAIL  ({len(rows)} ledger rows read)")
        print("Teach it here and move its row in LEDGER-TAUGHT.md, or do without it, or "
              "name the chapter that teaches it.")
        fail = True
    else:
        later = sum(1 for r in rows if r[0] > n)
        print(f"used-early: 0  CLEAN - nothing used before its chapter "
              f"({len(rows)} ledger rows read, {later} owned by a later chapter)")
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
