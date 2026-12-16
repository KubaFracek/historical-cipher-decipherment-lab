"""Offline checks for the Cotta and Johannes Bonus slips."""
import unittest

from experiments.exp27_sforza_cotta.run import (
    OUT, RECORDS, decode, departures, letters, likeness, read_edition, read_key, table)


class CottaTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5437.04"] = edition["5437.04"].replace("tarde", "tardo")
        self.assertEqual([row[0] for row in departures(edition)], ["5437.04"])

    def test_editorial_marks(self):
        self.assertEqual(letters("{clear} que[s]to brigat[a<o] vò"), "quetobrigatouo")

    def test_two_copies_agree(self):
        self.assertGreater(likeness("5443", "5499", read_key("5443")), 0.93)
        self.assertGreater(likeness("5496", "5497", read_key("5496")), 0.95)

    def test_counts_and_saved_table(self):
        doubtful = {r: sum(s["kind"] == "doubtful" for s in decode(r)) for r in RECORDS}
        self.assertEqual({r: n for r, n in doubtful.items() if n}, {"5507": 3})
        self.assertEqual(OUT.read_text(encoding="utf8"), table())


if __name__ == "__main__":
    unittest.main()
