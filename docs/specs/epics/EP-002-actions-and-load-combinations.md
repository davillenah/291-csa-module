# EP-002 Actions and load combinations
Harness: `291-csa-module` · Priority: 1 · Status: open

## Goal
Determine the loads every structure must resist.

## Scope
- Wind, snow and seismic actions.
- Load combinations.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `wind-action` module.
- [ ] `snow-action` module.
- [ ] `seismic-action` module.

## Source in EPC-291
calculation/structures. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
