# KrnlBLOOD

Native **Blood** (`.blood`) variant of the Skipo **Krnl** service kernel library (`Gut -> Krnl -> Frnl -> Kloks -> Floks -> Skipo`).

## Modules

- `krnl_blood.lifecycle` — 7-state deterministic service lifecycle (`Uninitialized -> Initializing -> Ready -> Starting -> Running -> Stopping -> Stopped`) with failure rollback transitions.
- `krnl_blood.registry` — Versioned service registry, capability discovery, dependency resolution, and cycle detection.
- `krnl_blood.queue` — Bounded FIFO task queue and `ExecutionContext` (cancellation, timeout, retry budget).
- `krnl_blood.validation` — `.krnl` service manifest validator.

## Verification

```sh
blood check
blood test
```
