# KrnlBLOOD Parity Matrix (vs. `dinilmusick/KrnlTS@8961858`)

| TypeScript Area (`KrnlTS`) | Blood Module (`KrnlBLOOD`) | Blood Ecosystem Replacement / Integration | Status |
| --- | --- | --- | --- |
| `src/lifecycle/*` | `krnl_blood.lifecycle` | Native Blood | Parity |
| `src/registry/*` | `krnl_blood.registry` | Native Blood | Parity |
| `packages/core/src/execution/*` | `krnl_blood.queue` | Native Blood | Parity |
| `packages/validate/*` | `krnl_blood.validation` | Native Blood | Parity |
| `src/events/*` | `krnl_blood.events` | Native Blood | Parity |
| `src/discovery/*` | `krnl_blood.discovery` | Native Blood | Parity |
| `src/connectivity/*`, `src/protocols/*`, `src/transports/*` | `krnl_blood.connectivity` | Native Blood; pair with `anomalyco/blood` `pkg/http`, `pkg/quic`, `pkg/jsonrpc` | Parity |
| `src/state/*` | `krnl_blood.state` | Native Blood CAS store; pair with `anomalyco/blood` `pkg/kv`, `ryuzcorp/blade`, `elcoosp/cicatrix` | Parity |
| `src/orchestration/*`, `src/runtime/*`, `src/services/*` | `krnl_blood.orchestration` | Native Blood | Parity |
| `src/telemetry/*` | `krnl_blood.telemetry` | Native Blood; pair with `anomalyco/blood` `pkg/otel`, `pkg/metrics`, `pkg/log` | Parity |
| `packages/cli`, `packages/create-krnl`, `packages/eslint-plugin` | CLI / lint tooling | Native `blood lint` + `elcoosp/aorte` (Blood CLI layer) | Ecosystem |
