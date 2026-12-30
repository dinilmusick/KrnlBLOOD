# KrnlBLOOD — Mycelium transport integration

Krnl is the reusable transport/protocol foundation consumed by Mycelium Omega. It does not own application discovery, Alpha registries, service naming, or bridge policy.

## Existing primitives

- `krnl_blood.connectivity` resolves endpoint schemes into `ProtocolKind` values: HTTP(S), WebSocket, UDP, P2P, and in-memory.
- `TransportEnvelope` carries a message ID, selected protocol, target, and payload.
- `MemoryTransport` is a deterministic in-memory adapter for local/testing use.
- `krnl_blood.discovery` stores discovered service descriptors and health/capability metadata.

## Omega integration boundary

Omega supplies the application/service destination and decides which connected peer/bridge is eligible. It then hands a transport request to a Krnl transport adapter. The adapter performs protocol-specific I/O and returns a transport result. On receipt, Omega forwards the request to the destination application's Alpha network; destination Alpha remains responsible for final local Fiber routing.

The transport layer must preserve:
- request/message ID and correlation ID;
- source and destination application identity;
- destination service identity;
- selected protocol and endpoint;
- response payload or structured transport failure.

Transport reachability is not authorization. The remote application remains responsible for authorizing access to its exposed services. Credential storage and grants remain outside Omega and Krnl connectivity.

## Error boundary

Krnl reports transport-level failures such as unsupported protocol, invalid endpoint, connection failure, remote closure, and transport timeout. Omega maps these to bridge-level errors while preserving the original transport code and message. Errors returned by a remote service are not transport failures and must remain distinguishable.

## Runtime capability boundary

The current portable connectivity module includes endpoint resolution, a transport envelope, and an in-memory adapter. It does not itself implement production HTTP, WebSocket, UDP, P2P, or MCP I/O. Those require concrete host/runtime adapters. Omega must consume those adapters rather than implement parallel protocol stacks.
