"""Build the reading-status overview at the top of README.md.

For every letter we have edited, count the cipher words of our edition and the
words left unread (a gap such as ``[...]`` or a ``?``). Clear text in ``{...}``
is not counted. The share of words read is drawn as a small bar
(``assets/progress/``), next to a status badge (``assets/status/``), and the
table is written between the ``reading-status`` markers in README.md.

    python -m src.reading_status          # rewrite the README block and the images
    python -m src.reading_status --check  # fail if the README block is out of date
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
README = ROOT / "README.md"
START, END = "<!-- reading-status:start -->", "<!-- reading-status:end -->"

GAP = re.compile(r"\[\s*(?:\.\.\.|…|\.\.|lost|hole|gap|\?|illegible)[^\]]*\]|\[\.+\s*\d*\]")

# status: (label, background, text colour)
STATUS = {
    "verified": ("Checked on the scans", "#0f3d24", "#56d364"),
    "checking": ("Check in progress", "#0b3a3a", "#39c5bb"),
    "full": ("Full reading", "#0c2d4f", "#79c0ff"),
    "partial": ("Partial reading", "#351c10", "#ff994e"),
    "check": ("Check of a reading", "#2d2f33", "#c9d1d9"),
    "queue": ("Queued", "#2a1a3d", "#d2a8ff"),
}

# (section, [(title, doc, year, records, status, sources, note)])
# sources: (experiment folder, record keys); None key = the whole edition
SECTIONS = [
    ("Sforza chancery · 1453–1460", [
        ("Pietro Cotta", "sforza_cotta.md", "1453", "R5437, R5443, R5444, R5467, R5495–R5499, R5507", "full",
         [("exp27_sforza_cotta", ["5443", "5499", "5437", "5444", "5467", "5507", "5496", "5497", "5498", "5495"])], ""),
        ("Johannes Bonus", "sforza_bonus.md", "1453", "R5516, R5519, R5522", "full",
         [("exp28_sforza_bonus", ["5516", "5519", "5522"])], "postscript to R5516 in another cipher unread"),
        ("R5445", "sforza_r5445.md", "1453", "R5445", "full", [("exp27_sforza_cotta", ["5445"])], ""),
        ("Nicodemo Tranchedini", "sforza_nicodemo.md", "c. 1455", "R5433, R5435", "full",
         [("exp31_sforza_nicodemo", ["5433", "5435"])], ""),
        ("Federico of Urbino to the duke", "sforza_r5465.md", "1457–58", "R5465", "full",
         [("exp32_sforza_r5465", ["5465"])], ""),
        ("Federico of Urbino and Jacopo Piccinino", "sforza_urbino.md", "1458–59", "R5555, R5556, R5559, R5563", "full",
         [("exp29_sforza_urbino", ["5555", "5556", "5559", "5563"])], ""),
        ("A secret league of Milan, the king of Sicily and the pope", "sforza_r5464.md", "1450s", "R5464", "full",
         [("exp35_sforza_r5464", ["5464"])], ""),
        ("Letters to Otto del Carretto", "sforza_carretto.md", "1458", "R5448, R5449, R5486, R5487, R5530", "full",
         [("exp30_sforza_carretto", ["5530", "5487", "5486", "5449", "5448"])], ""),
        ("The Doge of Genoa and the King of France", "sforza_fiesco.md", "c. 1457–58", "R5564, R5565, R5582–R5584", "full",
         [("exp42_sforza_fiesco", ["5564", "5565", "5582", "5583", "5584"])], "lower slip of R5582 in another cipher unread"),
        ("Blasio de Gradi in Genoa", "sforza_blasio.md", "from 1458", "R5391, R5568, R5574", "full",
         [("exp33_sforza_blasio", ["5391", "5568", "5574"])], ""),
        ("The galleys of Genoa and Provence", "sforza_galee.md", "1459/60", "R5459, R5460", "full",
         [("exp34_sforza_galee", ["5459", "5460"])], ""),
        ("A letter on learning to break ciphers", "sforza_r5463.md", "—", "R5463", "full",
         [("exp22_sforza_r5463", [None])], ""),
    ]),
    ("Sforza chancery · 1464–1472", [
        ("Seven letters from Sarzana", "sforza_sarzana.md", "c. 1464–68", "R5562, R5572, R5573, R5575–R5577", "full",
         [("exp39_sforza_sarzana", ["5562", "5572", "5573", "5575", "5576", "5577"])], "second, independent reading after CypherSolver"),
        ("A spy in Bologna · R5528", "sforza_r5528.md", "1471", "R5528", "verified",
         [("exp23_sforza_r5528", [None])], "second transcription + scans; 1 sign open"),
        ("A spy in Bologna · R5579", "sforza_r5579.md", "1472", "R5579", "verified",
         [("exp24_sforza_r5579", [None])], "second transcription + scans; 2 places by sense"),
        ("A spy in Bologna · R5488", "sforza_r5488.md", "1472", "R5488", "verified",
         [("exp25_sforza_r5488", [None])], "second transcription + scans; 8 places by sense"),
        ("A spy in Bologna · R5581", "sforza_r5581.md", "1472", "R5581", "full",
         [("exp26_sforza_r5581", [None])], "holes and damage in 14 places"),
    ]),
    ("Sforza chancery · undated and 16th century", [
        ("Peace and a march from Basel", "sforza_basilea.md", "—", "R5462", "full", [("exp38_sforza_basilea", ["5462"])],
         "three code signs unexplained"),
        ("Articles for hired captains", "sforza_summario.md", "—", "R5493", "full",
         [("exp36_sforza_summario", ["5493"])], ""),
        ("The pope, the Medici and the Swiss", "sforza_verulano.md", "c. 1513–15", "R5500, R5553", "full",
         [("exp37_sforza_verulano", ["5500", "5553"])], ""),
    ]),
    ("Other archives", [
        ("Machiavelli · two dispatches", "cyphersolver_submission_machiavelli_1510.md", "1510", "BNCF V/125, V/134", "check",
         [], "compared with the Fachard 2011 edition"),
        ("Simon Dörffler", "dorffler_1689.md", "1689", "Riksarkivet", "partial", [], "numeric fragment"),
        ("Teodor Wessel", "wessel_1771.md", "1771", "AP Łódź", "partial", [], "uncertain supplements"),
    ]),
    ("Next targets", [
        ("R5586 from Sarzana", "BLOCKED.md", "c. 1464–68", "R5586", "queue", [], "CypherSolver c. 85%; hole in the leaf"),
        ("Family C (Brandolini)", "BLOCKED.md", "1453", "R5502–R5518", "queue", [], "CypherSolver c. 65%; 200 dpi scans too weak"),
        ("Antonio de Leyva, nomenclator", "leyva_1529.md", "1529", "R5482, R5485", "queue", [], "EXP41: both letters transcribed; too little text, waits for the key"),
    ]),
]


def words(text):
    text = GAP.sub(" \x00 ", re.sub(r"\{[^}]*\}", " ", text)).replace("?", "\x00")
    return [w for w in re.split(r"[\s,;:.!()\"'’]+", text) if re.search(r"[A-Za-zÀ-ÿ\x00]", w)]


def edition_counts(folder):
    """Record key -> (words, unread words) for one experiment's edition."""
    counts = {}
    for path in sorted((EXP / folder).glob("edition*.txt")):
        for line in path.read_text(encoding="utf8").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            key, _, text = line.partition(" ")
            head = key.split(".")[0]
            rec = head if len(head) == 4 and head.isdigit() else None
            ws = words(text)
            n, g = counts.get(rec, (0, 0))
            counts[rec] = (n + len(ws), g + sum("\x00" in w for w in ws))
    return counts


def share(sources):
    total = unread = 0
    for folder, recs in sources:
        counts = edition_counts(folder)
        for rec in recs:
            n, g = counts[rec]
            total, unread = total + n, unread + g
    return (total, unread)


def pct_text(p):
    return (f"{p:.0f}" if p == int(p) else f"{p:.1f}")+ "%"


def bar_svg(p):
    fill = "#56d364" if p >= 99.95 else "#79c0ff" if p >= 95 else "#ff994e"
    w = round(84 * p / 100, 1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="156" height="22" viewBox="0 0 156 22">'
            f'<title>{pct_text(p)} of words read</title>'
            f'<rect width="156" height="22" rx="11" fill="#161b22"/>'
            f'<rect x="8" y="8" width="84" height="6" rx="3" fill="#30363d"/>'
            f'<rect x="8" y="8" width="{w}" height="6" rx="3" fill="{fill}"/>'
            f'<text x="148" y="15.5" text-anchor="end" fill="#e6edf3" font-family="DejaVu Sans, Arial, sans-serif" '
            f'font-weight="bold" font-size="11.5">{pct_text(p)}</text></svg>\n')


def badge_svg(label, bg, fg):
    w = round(16 + 7.4 * len(label))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="22" viewBox="0 0 {w} 22">'
            f'<title>{label}</title><rect width="{w}" height="22" rx="11" fill="{bg}"/>'
            f'<text x="{w / 2}" y="15.5" text-anchor="middle" fill="{fg}" font-family="DejaVu Sans, Arial, sans-serif" '
            f'font-weight="bold" font-size="11.5">{label}</text></svg>\n')


def build():
    """Return the README block and the image files {path: text}."""
    files = {}
    for key, (label, bg, fg) in STATUS.items():
        files[f"assets/status/{key}.svg"] = badge_svg(label, bg, fg)
    lines, letters, full, verified = [], 0, 0, 0
    for section, rows in SECTIONS:
        lines += [f"### {section}", "", "| Document | Year | Records | Words read | Status | Notes |",
                  "| --- | --- | --- | --- | --- | --- |"]
        for title, doc, year, recs, status, sources, note in rows:
            if sources:
                n, g = share(sources)
                p = round(100 * (n - g) / n, 1)
                name = f"p{int(round(p * 10)):04d}.svg"
                files[f"assets/progress/{name}"] = bar_svg(p)
                bar = f"![{pct_text(p)}](assets/progress/{name})"
                letters += 1
                full += p >= 95
                verified += status == "verified"
            else:
                bar = "—"
            badge = f"![{STATUS[status][0]}](assets/status/{status}.svg)"
            lines.append(f"| [{title}](docs/{doc}) | {year} | {recs} | {bar} | {badge} | {note} |")
        lines.append("")
    head = [START, "",
            f"**{letters} editions of cipher letters** · {full} read in at least 95% of their words · "
            f"{verified} checked on the scans against a second, independent transcription.", "",
            "The bar shows the share of cipher words in our edition that read as sense. A word with a gap (`[...]`) "
            "or a question mark counts as unread; clear text is not counted. Sign values set from the sense do not "
            "lower the bar; the write-up of each letter lists them. *Full reading* is one reader's reading; "
            "*Checked on the scans* means that the signs were compared with a second, independent transcription "
            "and every difference was looked at on the image ([EXP40](docs/sforza_second_check.md)). Each write-up "
            "gives the text in the original language with English and Polish translations.", "",
            f"*Po polsku:* {letters} edycji listów, {full} przeczytanych w co najmniej 95% słów, {verified} sprawdzone "
            "na skanach z drugą, niezależną transkrypcją. Pasek to odsetek słów szyfru, które czytają się jako sens; "
            "większość opisów ma też tłumaczenie na polski.", ""]
    return "\n".join(head + lines + [END]), files


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    block, files = build()
    text = README.read_text(encoding="utf8")
    i, j = text.index(START), text.index(END) + len(END)
    new = text[:i] + block + text[j:]
    if args.check:
        stale = [p for p, t in files.items() if not (ROOT / p).exists() or (ROOT / p).read_text(encoding="utf8") != t]
        if new != text or stale:
            sys.exit("README reading status is out of date: run python -m src.reading_status")
        return
    for path, t in files.items():
        (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / path).write_text(t, encoding="utf8")
    README.write_text(new, encoding="utf8")


if __name__ == "__main__":
    main()
