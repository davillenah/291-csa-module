"""CSA-MC-01: isolated footing under declared combinations."""
import json
import unittest

from civilstructuralharness.core.errors import ParameterError
from civilstructuralharness.modules.footing_check import domain, parameters
from civilstructuralharness.modules.footing_check.module import FootingCheckModule
from tests.support import EXAMPLES

RAW = json.loads((EXAMPLES / "steel-shed" / "inputs" / "footing-check.json").read_text(encoding="utf-8"))
WEIGHT = 2.0 * 1.6 * 0.6 * 24 + 2.0 * 1.6 * 0.8 * 18


class FootingTest(unittest.TestCase):
    def setUp(self):
        self.p = parameters.parse(RAW)
        self.found = {c.name: domain.check(self.p.footing, domain.combine(self.p.cases, c.factors)) for c in self.p.combinations}

    def test_full_contact_inside_the_kern(self):
        x = self.found["S1"]
        self.assertAlmostEqual(x.vertical_kn, 180 + WEIGHT)
        self.assertEqual(x.contact, "full")
        self.assertAlmostEqual(x.q_max_kpa, x.vertical_kn / 3.2 * (1 + 6 * (10 / x.vertical_kn) / 2))

    def test_one_eccentricity_outside_the_kern_bears_on_part_of_the_base(self):
        x = self.found["E1"]
        moment = 0.9 * 6 + 38 + 22 * 0.6  # the horizontal force acts at the top
        self.assertEqual(x.contact, "partial")
        self.assertAlmostEqual(x.ex_m, moment / x.vertical_kn)
        self.assertAlmostEqual(x.q_max_kpa, 2 * x.vertical_kn / (3 * 1.6 * (1.0 - x.ex_m)))
        self.assertAlmostEqual(x.overturning_y, x.vertical_kn * 1.0 / moment)
        self.assertAlmostEqual(x.sliding, 0.45 * x.vertical_kn / 22)

    def test_uplift_and_biaxial_partial_contact_are_not_given_a_pressure(self):
        f = self.p.footing
        self.assertEqual(domain.check(f, (-500, 0, 0, 0, 0)).contact, "uplift")
        x = domain.check(f, (50, 60, 60, 0, 0))
        self.assertEqual(x.contact, "biaxial_partial")
        self.assertIsNone(x.q_max_kpa)

    def test_a_failing_check_blocks(self):
        raw = json.loads(json.dumps(RAW))
        raw["soil"]["allowable_pressure_kpa"] = 100
        module = FootingCheckModule()
        p = module.parse(raw)
        self.assertEqual(len(module.blockers(p, module.compute(p, {}))), 1)  # S2 reaches 114 kPa

    def test_a_combination_naming_an_unknown_case_is_refused(self):
        raw = json.loads(json.dumps(RAW))
        raw["combinations"]["items"][0]["factors"]["S"] = 1.0
        with self.assertRaises(ParameterError):
            parameters.parse(raw)


if __name__ == "__main__":
    unittest.main()
