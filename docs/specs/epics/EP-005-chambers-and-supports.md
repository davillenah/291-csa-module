# EP-005 Chambers and supports
Harness: `291-csa-module` · Priority: 2 · Status: open

## Goal
Check underground chambers and equipment supports.

## Scope
- Underground chambers under traffic.
- Supports for equipment and cable trays.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `chamber-check` module.
- [ ] `support-check` module.

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
