# KrnlBLOOD

Native **Blood** (`.blood`) variant of the Skipo **Krnl** service kernel library (`Gut -> Krnl -> Frnl -> Kloks -> Floks -> Skipo`).

## Modules

- `krnl_blood.lifecycle` — 7-state deterministic service lifecycle (`Uninitialized -> Initializing -> Ready -> Starting -> Running -> Stopping -> Stopped`) with failure rollback transitions.
- `krnl_blood.registry` — Versioned service registry, capability discovery, dependency resolution, and cycle detection.
- `krnl_blood.queue` — Bounded FIFO task queue and `ExecutionContext` (cancellation, timeout, retry budget).
- `krnl_blood.validation` — `.krnl` service manifest validator.
- `krnl_blood.connectivity`, `krnl_blood.discovery`, `krnl_blood.bridge_contract` — protocol resolution, transport envelopes, service discovery, and typed transport request/response metadata consumed by Mycelium Omega. Concrete network I/O remains the responsibility of host/runtime adapters. See `MYCELIUM-BRIDGE.md`.

## Verification

```sh
blood check
blood test
```
