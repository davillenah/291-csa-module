# Product backlog

Macro backlog: one line per epic. Each epic has its PRD with the stories; the stories enter the sprint backlog only when
the epic is started. `CHG` is a change left open by an earlier modification. Priority: 1 highest. Status: open,
in progress, blocked, done. No project data here.

Scope: civil and structural engineering harness. One discipline is finished before the next starts.

## Epics
| ID | Epic | Goal | PRD | Priority | Status |
|---|---|---|---|---|---|
| EP-001 | Foundation | Engine ready and the shared facts of every civil-structural study in one design basis, fed by standards data. | `docs/specs/epics/EP-001-foundation.md` | 1 | in progress |
| EP-002 | Actions and load combinations | Determine the loads every structure must resist. | `docs/specs/epics/EP-002-actions-and-load-combinations.md` | 1 | open |
| EP-003 | Steel and concrete members | Check beams, columns and slabs. | `docs/specs/epics/EP-003-steel-and-concrete-members.md` | 2 | open |
| EP-004 | Foundations and geotechnics | Size foundations from soil data. | `docs/specs/epics/EP-004-foundations-and-geotechnics.md` | 2 | in progress |
| EP-005 | Chambers and supports | Check underground chambers and equipment supports. | `docs/specs/epics/EP-005-chambers-and-supports.md` | 2 | open |
| EP-006 | Deliverables | Issue the documents of the discipline in Spanish and English, rebuilt from templates on every run. | `docs/specs/epics/EP-006-deliverables.md` | 3 | open |
| EP-007 | Contracts and integration | Exchange data with the other harnesses only through the versioned communication contract. | `docs/specs/epics/EP-007-contracts-and-integration.md` | 2 | open |

## Changes
| ID | Change | Impact | Paths | Priority | Status |
|---|---|---|---|---|---|
| CHG-001 | `footing-check` (CSA-MC-01): isolated rectangular footing under declared combinations of the column reactions: linear soil pressure (full contact or one eccentricity outside the kern), uplift, overturning and sliding. Combinations, allowable pressure, friction and safety factors declared with their source. Still open: the base regulations the owner chose (CIRSOC 101, 102, 103, 201, 301) are not in the library, so no load, combination factor or resistance is taken from them; biaxial partial contact; reinforced concrete design of the footing; steel members; actions of EP-002. | First calculation of the discipline. | `src/civilstructuralharness/modules/footing_check/` | 1 | in progress |
