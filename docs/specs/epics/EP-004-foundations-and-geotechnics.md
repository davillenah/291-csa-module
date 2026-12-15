# EP-004 Foundations and geotechnics
Harness: `291-csa-module` · Priority: 2 · Status: in progress

## Goal
Size foundations from soil data.

## Scope
- Bearing capacity and settlement.
- Footings, piles and slabs on grade.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `bearing-capacity` module.
- [x] `footing-check` module, the soil check of `foundation-design` for isolated footings (CHG-001 keeps what is open).

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
