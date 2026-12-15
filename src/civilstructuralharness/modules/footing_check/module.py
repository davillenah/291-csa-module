"""Plugin facade of the isolated footing check."""
from pathlib import Path

from civilstructuralharness.contracts.envelope import Output
from civilstructuralharness.core import language
from civilstructuralharness.core.formatting import compact
from civilstructuralharness.core.module import Module
from civilstructuralharness.core.storage import read_json
from civilstructuralharness.modules.footing_check import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


def _n(value, digits=2):
    return "–" if value is None else compact(round(value, digits))


class FootingCheckModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        return tuple((c, domain.check(p.footing, domain.combine(p.cases, c.factors))) for c in p.combinations)

    @staticmethod
    def verdicts(p, c, x):
        """Each check that applies to the combination: name -> passes."""
        found = {}
        if c.kind in ("service", "both"):
            found["bearing"] = x.q_max_kpa is not None and x.q_max_kpa <= p.allowable_kpa
        if c.kind in ("stability", "both"):
            found["uplift"] = x.contact != "uplift"
            found["overturning"] = all(s is None or s >= p.overturning_min for s in (x.overturning_x, x.overturning_y))
            found["sliding"] = x.sliding is None or x.sliding >= p.sliding_min
        return found

    def outputs(self, p, r):
        rows = [dict(combination=c.name, vertical_kn=round(x.vertical_kn, 2), q_max_kpa=None if x.q_max_kpa is None else round(x.q_max_kpa, 1),
                     contact=x.contact, checks=self.verdicts(p, c, x)) for c, x in r]
        return [Output("structure.footing_checks", dict(footing=p.footing.tag, combinations=rows), "-")]

    def _problems(self, p, r, w):
        found = []
        for c, x in r:
            failed = [w["checks"][k] for k, ok in self.verdicts(p, c, x).items() if not ok]
            if failed:
                found.append(w["matters"]["fails"].format(combination=c.name, checks=", ".join(failed)))
            if x.contact == "biaxial_partial":
                found.append(w["matters"]["biaxial"].format(combination=c.name))
        return found

    def markers(self, p, r):
        w, f = words(), p.footing
        table = [w["header"], "|---|---|---|---|---|---|---|---|---|"]
        for c, x in r:
            v = self.verdicts(p, c, x)
            result = w["ok"] if all(v.values()) else w["fail"]
            table.append(f"| {c.name} | {_n(x.vertical_kn, 1)} | {_n(x.ex_m, 3)} / {_n(x.ey_m, 3)} | {w['contacts'][x.contact]} | "
                         f"{_n(x.q_max_kpa, 1) if 'bearing' in v else '–'} | {_n(x.overturning_x) if 'overturning' in v else '–'} | "
                         f"{_n(x.overturning_y) if 'overturning' in v else '–'} | {_n(x.sliding) if 'sliding' in v else '–'} | {result} |")
        cases = [w["cases_header"], "|---|---|---|---|---|---|"] + [f"| {name} | " + " | ".join(_n(v, 1) for v in values) + " |"
                                                                    for name, values in p.cases.items()]
        combos = "; ".join(f"{c.name} = " + " + ".join(f"{_n(k)}·{n}" for n, k in c.factors.items()) for c in p.combinations)
        matters = self._problems(p, r, w)
        return {"TAG": f.tag, "B": _n(f.length_m), "L": _n(f.width_m), "D": _n(f.depth_m), "COVER": _n(f.soil_cover_m),
                "GC": _n(f.concrete_kn_m3, 1), "GS": _n(f.soil_kn_m3, 1), "MU": _n(f.friction), "Q_ADM": _n(p.allowable_kpa, 0),
                "SOIL_SOURCE": p.soil_source, "FS_O": _n(p.overturning_min), "FS_S": _n(p.sliding_min), "SAFETY_SOURCE": p.safety_source,
                "CASES": "\n".join(cases), "COMBINATIONS": combos, "COMBINATIONS_SOURCE": p.combinations_source, "TABLE": "\n".join(table),
                "PASSED": str(sum(1 for c, x in r if all(self.verdicts(p, c, x).values()))), "TOTAL": str(len(r)),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in matters + [w["matters"]["scope"]])}

    def serialize(self, p, r):
        return dict(combinations=[dict(name=c.name, checks=self.verdicts(p, c, x)) for c, x in r])

    def blockers(self, p, r):
        return self._problems(p, r, words())
