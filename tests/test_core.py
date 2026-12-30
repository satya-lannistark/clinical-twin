import unittest
from lab.core import run
class CoreTests(unittest.TestCase):
    def test_conservation(self):
        r=run({"loss":0,"step":.1})
        self.assertLess(r["conservation_drift"],1e-10)
    def test_convergence(self):
        r=run({"exchange":.4,"step":.1})
        self.assertLess(r["endpoint_step_error"],1e-4)
        self.assertLess(r["trajectory"][-1]["sum"],1)
    def test_bounds(self):
        with self.assertRaises(ValueError):run({"step":0})
