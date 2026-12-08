# Security Protocols Lab

A staged, hands-on project for learning modern security protocol design and
analysis.

## Roadmap

| Stage | Topic | Status |
| --- | --- | --- |
| [Stage 1](stage-1-crypto-primitives/) | Cryptographic primitives and common misuse | In progress |
| [Stage 2](stage-2-proverif/) | Protocol modeling and verification with ProVerif | Planned |
| [Stage 3](stage-3-merkle-audit-log/) | Merkle-based audit logs and consistency proofs | Planned |
| [Stage 4](stage-4-research-note/) | Formal analysis summary and research note | Planned |

## Stage 1 quick start

Use the commands in [Stage 1 notes](stage-1-crypto-primitives/notes.md) to inspect
a live TLS 1.3 handshake and X.509 certificate.

## Repository layout

```text
stage-1-crypto-primitives/  TLS, AES-GCM, and nonce-reuse exercises
stage-2-proverif/           Security protocol formalization
stage-3-merkle-audit-log/   Append-only log experiments
stage-4-research-note/      Findings and a reproducible research note
```
