import unittest

from experiments.exp43_sforza_dec18.run import (
    RECORDS, bigrams, brandolini, check, key_for, replay, rows,
)


class SforzaDecemberTests(unittest.TestCase):
    def test_all_signs_have_an_entry_and_row_numbers_are_preserved(self):
        for record, total in (("5420", 14), ("5466", 10), ("5551", 10), ("5561", 5)):
            start = 2 if record == "5561" else 1
            assert [int(r[0]) for r in rows(record)] == list(range(start, start + total))
            assert len(list(replay(record))) == total
        assert len(rows("5441")) == 10 and "5441" not in RECORDS


    def test_reading_regressions(self):
        assert "il magnifico lorenzo" in next(replay("5420"))
        assert "messere petro cara" in next(replay("5466"))
        assert key_for("5551") == key_for("5561")
        assert "sonocosipochichenonloposonofare" in list(replay("5551"))[5]
        assert "prouedepresto" in list(replay("5561"))[3]
        assert brandolini() == ("miiacomndacesena", "miiacomodacesena")


    def test_fixed_label_controls(self):
        counts = bigrams()
        for record in RECORDS:
            _, n, observed, shuffled = check(record, counts)
            assert n > 150 and observed > shuffled
