# Product requirements

## Purpose
Civil and structural engineering harness: produce civil-structural engineering calculation reports and data from validated project inputs, with traceable results.

## Users
A designer who owns the project data, and the licensed professional who reviews and signs.

## In scope
- Actions on structures: wind, snow, seismic.
- Steel and reinforced concrete members.
- Foundations and geotechnics.
- Structural checks of chambers and equipment supports.
- Reports in Spanish or English, rebuilt from templates on every run, and numbered simulations with fictitious data.

## Out of scope
- Photovoltaic mounting structures design (`pv-harness`, which asks this harness for loads).
- Drawings (`291-dwg-module`).
- Approval of engineering.

## Requirements
1. A change in an earlier module propagates through the whole pipeline.
2. Templates hold no project data and are never written by code.
3. Offline runs are reproducible.
4. Nothing private is published to the repository.
5. No norm value is hard-coded: it is read from `knowledge/standards` and stays `pending review` until a person approves it.

## Epics
| ID | Epic | PRD |
|---|---|---|
| EP-001 | Foundation | `docs/specs/epics/EP-001-foundation.md` |
| EP-002 | Actions and load combinations | `docs/specs/epics/EP-002-actions-and-load-combinations.md` |
| EP-003 | Steel and concrete members | `docs/specs/epics/EP-003-steel-and-concrete-members.md` |
| EP-004 | Foundations and geotechnics | `docs/specs/epics/EP-004-foundations-and-geotechnics.md` |
| EP-005 | Chambers and supports | `docs/specs/epics/EP-005-chambers-and-supports.md` |
| EP-006 | Deliverables | `docs/specs/epics/EP-006-deliverables.md` |
| EP-007 | Contracts and integration | `docs/specs/epics/EP-007-contracts-and-integration.md` |
