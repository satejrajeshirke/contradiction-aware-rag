import unittest
from contra_rag.mod import ContradictionDetector
class T(unittest.TestCase):
    def test_c(self):
        c = ContradictionDetector.find_numeric_conflicts(["latency is 20", "latency is 90"])
        self.assertEqual(c, [("latency", "20", "90")])
