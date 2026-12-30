# Blood architecture constraints

This document ports the applicable KrnlTS structural constraints into native Blood repositories. The TypeScript validator does not parse `.blood` files, so Blood needs its own source-aware checks rather than assuming `krnlts-validate` applies.

## Enforced source rules

1. **200 lines maximum per `.blood` source file.** More than 200 is a build failure.
2. **Refactor threshold at 180 lines.** Files at or above 180 produce a warning so extraction begins before the hard limit.
3. **One module namespace per file.** Every source file must declare exactly one namespace. A module may contain the types and functions that implement that single responsibility; this is not an artificial one-function-per-file rule.
4. **Tests are source files too.** Test modules are subject to the same 200-line limit and should be split by concern.

The package metadata file `package.blood` is not a source module and is excluded from namespace and line checks.

## Source architecture rules to preserve

- Keep modules cohesive and single-responsibility; split unrelated service concerns into separate files/namespaces.
- Keep public contracts separate from implementation, adapters, persistence and tests where those are independently meaningful.
- Avoid duplicated behavior; extract genuinely shared behavior into a reusable module.
- Keep orchestration at the correct layer. Krnl owns within-service functionality composition; Skipo owns cross-service/application orchestration.
- Preserve typed contracts, deterministic lifecycle and structured errors.
- Keep platform-specific I/O behind explicit adapters.

The KrnlTS limits of 20 substantive lines in `main_function/logic.ts` and 30 lines in `helper_functions/*.ts` are path- and TypeScript-AST-specific. They are not silently reinterpreted as universal Blood limits. A Blood-aware function-complexity rule should be added only with parser-backed tests that correctly handle Blood syntax.

## Required CI gates

1. `blood check` — parse/type/semantic check.
2. `blood lint` — language lint.
3. `blood test` — native backend tests.
4. `blood test --engine vm` — VM backend tests.
5. `blood test --engine vm -k "property:" --seeds 0:16` — deterministic property-test sweep.
6. `python3 scripts/check_blood_architecture.py` — 200-line and one-namespace rules.
7. Effect audit — reject undeclared host-effect declarations where the repository policy requires zero.

A green compiler/test suite alone does not establish structural compliance; the architecture check is a separate mandatory gate.
