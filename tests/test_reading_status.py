from src.reading_status import ROOT, START, END, build, words


def test_gap_words_counted():
    ws = words("per lettere de {Theofilo} d? questo [...] ho")
    assert len(ws) == 7 and sum("\x00" in w for w in ws) == 2


def test_readme_block_current():
    block, files = build()
    text = (ROOT / "README.md").read_text(encoding="utf8")
    assert text[text.index(START):text.index(END) + len(END)] == block
    for path, svg in files.items():
        assert (ROOT / path).read_text(encoding="utf8") == svg
