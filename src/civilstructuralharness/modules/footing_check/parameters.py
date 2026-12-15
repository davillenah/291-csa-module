"""Inputs of the footing check: the footing, the soil, the load cases and the combinations. Every value is declared."""
from dataclasses import dataclass

from civilstructuralharness.core.errors import ParameterError
from civilstructuralharness.core.parameters import ParameterReader

COMPONENTS = ("n_kn", "mx_knm", "my_knm", "hx_kn", "hy_kn")


@dataclass(frozen=True)
class Footing:
    tag: str
    length_m: float
    width_m: float
    depth_m: float
    soil_cover_m: float
    concrete_kn_m3: float
    soil_kn_m3: float
    friction: float


@dataclass(frozen=True)
class Combination:
    name: str
    factors: dict  # case -> factor
    kind: str  # "service" checks the bearing pressure; "stability" checks overturning and sliding; "both"


@dataclass(frozen=True)
class Parameters:
    footing: Footing
    allowable_kpa: float
    soil_source: str
    overturning_min: float
    sliding_min: float
    safety_source: str
    cases: dict  # name -> (N, Mx, My, Hx, Hy)
    combinations: tuple
    combinations_source: str


def parse(raw):
    root = ParameterReader(raw, "footing-check")
    f, soil, safety = root.section("footing"), root.section("soil"), root.section("safety")
    footing = Footing(f.text("tag"), f.number("length_m", 0.1, 50), f.number("width_m", 0.1, 50), f.number("depth_m", 0.05, 10),
                      f.number("soil_cover_m", 0, 20), f.number("concrete_unit_weight_kn_m3", 1, 40),
                      soil.number("unit_weight_kn_m3", 1, 40), soil.number("friction_coefficient", 0.01, 2))
    cases = {c.text("name"): tuple(c.number(k, -1e6, 1e6, default=0.0) for k in COMPONENTS) for c in root.items("load_cases")}
    combos = root.section("combinations")
    combinations = []
    for c in combos.items("items"):
        factors = {k: float(v) for k, v in c.raw("factors").items()}
        unknown = sorted(set(factors) - set(cases))
        if unknown:
            raise ParameterError(f"{c._where('factors')}: load case {unknown[0]!r} is not declared")
        kind = c.text("checks")
        if kind not in ("service", "stability", "both"):
            raise ParameterError(f"{c._where('checks')}: one of service, stability, both")
        combinations.append(Combination(c.text("name"), factors, kind))
    if not combinations:
        raise ParameterError("footing-check.combinations.items: at least one combination")
    return Parameters(footing, soil.number("allowable_pressure_kpa", 1, 10000), soil.text("source"),
                      safety.number("overturning_min", 1, 10), safety.number("sliding_min", 1, 10), safety.text("source"),
                      cases, tuple(combinations), combos.text("source"))
