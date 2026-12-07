#!/usr/bin/env bash
# The suite. It must end ALL GATES PASS.
#
# A gate nobody reads the output of is worse than no gate. When this says FAILED, find
# out which gate and why, every time. Read it with
#     bash tools/check-all.sh 2>&1 | grep -E 'FAIL|GATES'
# and NEVER through a `tail` (ledger entry 35).
#
# A GATE MUST PROVE IT READ SOMETHING (../GATES.md section 1). Every gate prints how many
# files it read, and a gate that read none exits 2 and never prints a pass. Before
# chapter 1 exists that is the true state and not a failure, so this script says so
# plainly instead of claiming a pass it has not earned.
#
# Every Python gate runs in the labs environment (labs/pyproject.toml), because
# verify-code.py runs the book's samples and they import NumPy and PyTorch. One
# interpreter for every gate means one answer to "which Python checked this?".
set -uo pipefail
cd "$(dirname "$0")/.."
export PATH="/opt/homebrew/bin:$PATH"
BOOK_SLUG="$(basename "$PWD")"
PY="uv run --quiet --project labs python"
fail=0
run () { printf '\n=== %s ===\n' "$1"; shift; "$@" || fail=1; }

CHAPTERS=$(ls markdown/[0-9][0-9]-*.md 2>/dev/null | grep -v '/00-' | wc -l | tr -d ' ')

# The lab gate runs with or without a chapter: a lab program exists before its chapter
# does (the program before the words), and a stale one is stale either way.
run "LABS     every program matches its saved output"      $PY tools/verify-labs.py

if [ "$CHAPTERS" = "0" ]; then
  printf '\n=== NO CHAPTERS YET ===\n'
  echo "markdown/ holds no numbered chapter, so every chapter gate would read nothing."
  echo "They are NOT run, and nothing below claims to have checked a chapter."
  echo "What is checked: the lab programs, that the book builds, and its contents tree."
else
  run "VOICE    the book never refers to its own origins"   $PY tools/verify-voice.py
  run "BOUNDARY none of the ten subjects not taught"        $PY tools/verify-boundary.py
  run "RENDER   markdown renders as written"                $PY tools/verify-render.py
  run "CODE     samples run; lab blocks match saved files"  $PY tools/verify-code.py
  run "ARITH    the arithmetic it can read holds"           $PY tools/verify-arithmetic.py
  run "RECORD   every chapter evidenced and fresh"          $PY tools/verify-record.py
  run "BANK     each record names the questions it owns"    $PY tools/verify-bank.py
  # Per chapter. Two of its three checks are verdicts, so it belongs in the suite.
  printf '\n=== INPUTS   nothing used before the book teaches it ===\n'
  read_n=0
  for ch in markdown/[0-9][0-9]-*.md; do
    case "$ch" in markdown/00-*) continue ;; esac
    [ -e "$ch" ] || continue
    read_n=$((read_n + 1))
    out=$($PY tools/verify-inputs.py "$ch" 2>&1) || {
      printf '%s\n' "$out" | grep -E 'BARE|EARLY|bare-terms|used-early'
      echo "  in $ch"
      fail=1
    }
  done
  echo "$read_n chapter(s) read"
  [ "$read_n" != "0" ] || { echo "this gate checked NOTHING"; fail=1; }
  run "GLOSSARY Appendix C matches every Key Terms table"   $PY tools/glossary.py --check
  run "CHEATSHT Appendix A matches every Worth Memorising"  $PY tools/cheatsheet.py --check
fi

printf '\n=== BUILD  0 overfull / 0 glyphs / 0 undefined ===\n'
if [ -f book.tex ] && [ -d ../latex ]; then
  make -C ../latex BOOK="$BOOK_SLUG" >/dev/null 2>&1 || { echo "build FAILED"; fail=1; }
  if [ -f book.log ]; then
    for pat in 'Overfull' 'Missing character' 'undefined' 'Undefined'; do
      n=$(grep -c "$pat" book.log || true)
      printf '%-22s %s\n' "$pat" "$n"
      [ "$n" = "0" ] || fail=1
    done
  else
    echo "no book.log after the build - this gate checked NOTHING"; fail=1
  fi
else
  echo "no book.tex here, or no ../latex - this gate checked NOTHING"; fail=1
fi

# After the build: both read what the build wrote.
if [ "$CHAPTERS" != "0" ]; then
  printf '\n=== INDEX  every automatic index entry is shaped like a term ===\n'
  $PY tools/verify-index.py || fail=1
fi

printf '\n=== CONTENTS the contents tree nests correctly ===\n'
$PY tools/verify-contents.py || fail=1

printf '\n'
if [ "$fail" != "0" ]; then
  echo "GATES FAILED"
elif [ "$CHAPTERS" = "0" ]; then
  echo "NO CHAPTERS YET - the labs and the build are proven; the chapter gates are waiting for chapter 1"
else
  echo "ALL GATES PASS"
fi
exit "$fail"
