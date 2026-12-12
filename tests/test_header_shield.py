import unittest
from header_shield import evaluate
class TestEvaluate(unittest.TestCase):
    def test_full_score(self):
        h = {k: "x" for k in ["Strict-Transport-Security","Content-Security-Policy",
             "X-Content-Type-Options","X-Frame-Options","Referrer-Policy","Permissions-Policy"]}
        self.assertEqual(evaluate(h)["score"], 100)
    def test_empty(self):
        self.assertEqual(evaluate({})["grade"], "F")
if __name__ == "__main__":
    unittest.main()
