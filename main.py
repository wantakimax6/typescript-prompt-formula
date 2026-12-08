#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

make.fun bounty: u-gabrieldo-one-shot-typescript-prompt-formula-7166b351
"One-Shot TypeScript Prompt Formula"

A small program (standard library only) that writes one text to
``output/entry.txt``: the reusable prompt formula a developer pastes to an
AI coding agent to produce a clean, zero-bug TypeScript app in a single pass.

The formula — SHIP-IT:

* S — SPEC first: goal, inputs/outputs, and three testable done-checks, all
  fitting in five lines, before a single line of code exists.
* H — HARD types: tsconfig strict plus noUncheckedIndexedAccess and
  exactOptionalPropertyTypes; zero escape hatches; unknown input is parsed
  at every boundary, never cast.
* I — ISOLATE errors: every failure is a typed Result<T, E> or a named
  error; nothing is silently caught or swallowed.
* P — PROVE with tests: a failing test first for each behaviour, edge, and
  failure path, then the smallest code that passes.
* I — INSPECT the gates: typecheck, lint, tests, and build must all exit 0
  with zero warnings; fix the cause, never the gate.
* T — TRY it live: run the app end to end as a real user, happy path plus
  one hostile input, and paste the commands, exit codes, test counts, and
  file list as proof. No proof means not shipped.

Placeholders ([APP], [USER], [STACK], [GOAL], [INPUTS->OUTPUTS], [DONE])
keep it reusable across projects, and the [FAST] / [STRICT] variants dial
the test burden without ever touching the gates.

The gate only accepts UTF-8 text of 1 to 1000 characters, not only
whitespace. The program checks those rules itself before it writes
anything, so a bad edit fails loudly here instead of silently failing in
the grader. Character count is by Unicode code point, matching the gate.
"""

import os
import sys

# The entry text, exactly as it must appear in /output/entry.txt.
# 995 characters. Keep it inside the 1-1000 gate when editing.
FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] for [USER] on [STACK] "
    "in one pass \u2014 SHIP-IT:\n"
    "S \u2014 SPEC first: [GOAL], [INPUTS\u2192OUTPUTS], [DONE: 3 testable checks]. "
    "No code until it fits in 5 lines.\n"
    "H \u2014 HARD types: tsconfig strict + noUncheckedIndexedAccess + "
    "exactOptionalPropertyTypes. Zero any, @ts-ignore, as-casts, !. Parse "
    "unknown input at boundaries (zod); never cast.\n"
    "I \u2014 ISOLATE errors: every failure is typed Result<T,E> or a named "
    "error; no silent catch, no swallowed rejection, no TODO/stub.\n"
    "P \u2014 PROVE with tests: failing test first per behaviour, edge, "
    "failure path; then the smallest code that passes.\n"
    "I \u2014 INSPECT gates: tsc --noEmit, lint --max-warnings 0, tests, "
    "build \u2014 all exit 0 with zero warnings. Fix the cause, never the gate.\n"
    "T \u2014 TRY it live: run it end-to-end as a real user, happy path + one "
    "hostile input. Then paste commands, exit codes, test counts, files as "
    "proof. No proof = not shipped.\n"
    "Variants: [FAST] smoke test only; [STRICT] \u226590% branch coverage + "
    "no new deps."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def check(text: str) -> str | None:
    """Return a problem description when the text breaks a gate rule."""
    if not text.strip():
        return "entry is empty or only whitespace"
    if len(text) < MIN_CHARS:
        return f"entry is {len(text)} characters, below the {MIN_CHARS} minimum"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} characters, over the {MAX_CHARS} maximum"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not valid UTF-8: {exc}"
    return None


def main() -> int:
    problem = check(FORMULA)
    if problem is not None:
        print(f"gate check failed: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORMULA)
    print(f"wrote {len(FORMULA)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
