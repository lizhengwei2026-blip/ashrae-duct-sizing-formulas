import unittest
from duct_formulas import round_duct_diameter_in, velocity_fpm, huebscher_equiv_diameter_in


class TestDuctFormulas(unittest.TestCase):
    def test_400_cfm_equal_friction(self):
        d = round_duct_diameter_in(400, 0.08)
        self.assertTrue(9.5 < d < 10.6, f"Unexpected diameter: {d}")
        v = velocity_fpm(400, 10.0)
        self.assertTrue(700 < v < 760, f"Unexpected velocity: {v}")

    def test_huebscher(self):
        deq = huebscher_equiv_diameter_in(12, 8)
        self.assertTrue(10.5 < deq < 11.0)


if __name__ == "__main__":
    unittest.main()
