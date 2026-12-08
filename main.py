#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

make.fun bounty: u-gabrieldo-one-shot-typescript-prompt-formula-7166b351
"One-Shot TypeScript Prompt Formula"

A small program (standard library only) that writes one text to
``entry.txt`` under ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``): the
reusable prompt formula a developer pastes to an AI coding agent to
produce a clean, zero-bug TypeScript app in a single pass.

Output contract: the text is UTF-8 of 1 to 1000 characters, not only
whitespace, with no trailing newline. The program checks those rules
itself — with a specific error per gate — before it writes anything,
so a bad edit fails loudly here instead of silently failing in the
grader. Character count is by Unicode code point, matching the gate.
Nothing is written under the repository root.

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
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


class EntryError(ValueError):
    """A gate violation in the entry text, with a specific message."""


def check_structure(text: str) -> str | None:
    """The formula is a SHIP-IT mnemonic: all six steps plus variants."""
    missing = [
        marker
        for marker in ("S \u2014", "H \u2014", "I \u2014", "P \u2014", "T \u2014", "Variants:")
        if marker not in text
    ]
    if missing:
        return f"formula is missing its parts: {', '.join(missing)}"
    return None


def check(text: str) -> str | None:
    """Return a problem description when the text breaks a gate rule."""
    if not isinstance(text, str):
        return f"entry is not text (got {type(text).__name__})"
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
    return check_structure(text)


def validate(text: str) -> None:
    """Raise EntryError naming the exact gate the text breaks."""
    problem = check(text)
    if problem is not None:
        raise EntryError(problem)


def output_dir() -> str:
    """The directory the entry is written to (env override or default)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry(text: str, out_dir: str) -> tuple[str, bytes]:
    """Validate, write, and read back the entry; return (path, bytes)."""
    validate(text)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise EntryError("written entry.txt is not byte-identical to the text")
    return out_path, written


def main(argv: list[str] | None = None) -> int:
    try:
        out_path, written = write_entry(FORMULA, output_dir())
    except EntryError as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(FORMULA)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
