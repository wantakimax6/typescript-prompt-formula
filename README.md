# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/wantakimax6/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/wantakimax6/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula (995 characters) a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one pass — structured as the mnemonic **SHIP-IT**, one concrete step per letter:

> You are a senior TypeScript engineer. Build [APP] for [USER] on [STACK] in one pass — SHIP-IT:
> S — SPEC first: [GOAL], [INPUTS→OUTPUTS], [DONE: 3 testable checks]. No code until it fits in 5 lines.
> H — HARD types: tsconfig strict + noUncheckedIndexedAccess + exactOptionalPropertyTypes. Zero any, @ts-ignore, as-casts, !. Parse unknown input at boundaries (zod); never cast.
> I — ISOLATE errors: every failure is typed Result<T,E> or a named error; no silent catch, no swallowed rejection, no TODO/stub.
> P — PROVE with tests: failing test first per behaviour, edge, failure path; then the smallest code that passes.
> I — INSPECT gates: tsc --noEmit, lint --max-warnings 0, tests, build — all exit 0 with zero warnings. Fix the cause, never the gate.
> T — TRY it live: run it end-to-end as a real user, happy path + one hostile input. Then paste commands, exit codes, test counts, files as proof. No proof = not shipped.
> Variants: [FAST] smoke test only; [STRICT] ≥90% branch coverage + no new deps.

## About this entry

Entry for the make.fun bounty [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351).

`main.py` (Python standard library only) writes the formula above to `output/entry.txt`. Run it from anywhere:

```sh
python3 main.py
```

The program checks the gate rules itself before writing: the entry must be 1–1000 characters of UTF-8 text, not only whitespace.
