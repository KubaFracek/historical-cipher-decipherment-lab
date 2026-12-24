import unittest

from experiments.exp45_sforza_review.run import HERE, audit, check_edition, compare_name, sample
from experiments.exp45_sforza_review.compare import slots, vary


class TestSforzaReview(unittest.TestCase):
    def test_counts_and_mechanical_replay(self):
        self.assertEqual(audit(), {
            "5466": {"read": 82, "hole": 28},
            "5420": {"read": 73, "hole": 91},
            "5551": {"read": 59, "hole": 16, "span": 24, "clear": 10},
            "5561": {"read": 19, "hole": 8, "span": 14, "clear": 5},
        })

    def test_sample(self):
        lines = list(sample())
        self.assertEqual([n for n, _ in lines], [f"{i:02}" for i in range(1,21)])
        self.assertEqual((HERE/"sample_replay.txt").read_text(encoding="utf-8").splitlines(),
                         [n+" "+s for n, s in lines])
        self.assertIn("ge[b/h]ruarii", dict(lines)["19"])
        self.assertNotIn("1473", dict(lines)["19"])

    def test_conditional_name_reading(self):
        self.assertEqual(compare_name(), ("alissrandum", "aliprandum", "aliprandis"))

    def test_edition(self):
        self.assertEqual(check_edition(), {"unmarked": 302, "marked": 89})
        self.assertEqual(sum(row[2].count("K") for row in slots()), 45)

    def test_paired_strokes(self):
        n, ranks = vary()
        self.assertEqual(n, 21)
        self.assertEqual(ranks[0][:2], ("p", 7))
        self.assertEqual(ranks[1][:2], ("c", 2))
        self.assertNotIn("per", ranks[0][2].split())
