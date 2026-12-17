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
    "verified": ("Sprawdzone na skanach", "#0f3d24", "#56d364"),
    "checking": ("Weryfikacja w toku", "#0b3a3a", "#39c5bb"),
    "full": ("Pełny odczyt", "#0c2d4f", "#79c0ff"),
    "partial": ("Odczyt częściowy", "#351c10", "#ff994e"),
    "check": ("Sprawdzenie odczytu", "#2d2f33", "#c9d1d9"),
    "queue": ("W kolejce", "#2a1a3d", "#d2a8ff"),
}

# (section, [(title, doc, year, records, status, sources, note)])
# sources: (experiment folder, record keys); None key = the whole edition
SECTIONS = [
    ("Kancelaria Sforzów · lata 1453–1460", [
        ("Pietro Cotta", "sforza_cotta.md", "1453", "R5437, R5443, R5444, R5467, R5495–R5499, R5507", "full",
         [("exp27_sforza_cotta", ["5443", "5499", "5437", "5444", "5467", "5507", "5496", "5497", "5498", "5495"])], ""),
        ("Johannes Bonus", "sforza_bonus.md", "1453", "R5516, R5519, R5522", "full",
         [("exp28_sforza_bonus", ["5516", "5519", "5522"])], "dopisek pod R5516 w innym szyfrze nieczytany"),
        ("R5445", "sforza_r5445.md", "1453", "R5445", "full", [("exp27_sforza_cotta", ["5445"])], ""),
        ("Nicodemo Tranchedini", "sforza_nicodemo.md", "ok. 1455", "R5433, R5435", "full",
         [("exp31_sforza_nicodemo", ["5433", "5435"])], ""),
        ("Federico z Urbino do księcia", "sforza_r5465.md", "1457–58", "R5465", "full",
         [("exp32_sforza_r5465", ["5465"])], ""),
        ("Federico z Urbino i Jacopo Piccinino", "sforza_urbino.md", "1458–59", "R5555, R5556, R5559, R5563", "full",
         [("exp29_sforza_urbino", ["5555", "5556", "5559", "5563"])], ""),
        ("Tajna liga Mediolanu, króla Sycylii i papieża", "sforza_r5464.md", "lata 1450.", "R5464", "full",
         [("exp35_sforza_r5464", ["5464"])], ""),
        ("Listy do Ottona del Carretto", "sforza_carretto.md", "1458", "R5448, R5449, R5486, R5487, R5530", "full",
         [("exp30_sforza_carretto", ["5530", "5487", "5486", "5449", "5448"])], ""),
        ("Blasio de Gradi w Genui", "sforza_blasio.md", "od 1458", "R5391, R5568, R5574", "full",
         [("exp33_sforza_blasio", ["5391", "5568", "5574"])], ""),
        ("Galery Genui i Prowansji", "sforza_galee.md", "1459/60", "R5459, R5460", "full",
         [("exp34_sforza_galee", ["5459", "5460"])], ""),
        ("List o nauce łamania szyfrów", "sforza_r5463.md", "—", "R5463", "full",
         [("exp22_sforza_r5463", [None])], ""),
    ]),
    ("Kancelaria Sforzów · lata 1464–1472", [
        ("Siedem listów z Sarzany", "sforza_sarzana.md", "ok. 1464–68", "R5562, R5572, R5573, R5575–R5577", "full",
         [("exp39_sforza_sarzana", ["5562", "5572", "5573", "5575", "5576", "5577"])], "drugi niezależny odczyt po CypherSolver"),
        ("Szpieg w Bolonii · R5528", "sforza_r5528.md", "1471", "R5528", "verified",
         [("exp23_sforza_r5528", [None])], "druga transkrypcja + skany; 1 znak otwarty"),
        ("Szpieg w Bolonii · R5579", "sforza_r5579.md", "1472", "R5579", "verified",
         [("exp24_sforza_r5579", [None])], "druga transkrypcja + skany; 2 miejsca z sensu"),
        ("Szpieg w Bolonii · R5488", "sforza_r5488.md", "1472", "R5488", "verified",
         [("exp25_sforza_r5488", [None])], "druga transkrypcja + skany; 8 miejsc z sensu"),
        ("Szpieg w Bolonii · R5581", "sforza_r5581.md", "1472", "R5581", "full",
         [("exp26_sforza_r5581", [None])], "dziury i uszkodzenia w 14 miejscach"),
    ]),
    ("Kancelaria Sforzów · bez daty i XVI wiek", [
        ("Pokój i marsz z Bazylei", "sforza_basilea.md", "—", "R5462", "full", [("exp38_sforza_basilea", ["5462"])],
         "trzy znaki kodu bez objaśnienia"),
        ("Artykuły dla najemnych kapitanów", "sforza_summario.md", "—", "R5493", "full",
         [("exp36_sforza_summario", ["5493"])], ""),
        ("Papież, Medyceusze i Szwajcarzy", "sforza_verulano.md", "ok. 1513–15", "R5500, R5553", "full",
         [("exp37_sforza_verulano", ["5500", "5553"])], ""),
    ]),
    ("Inne archiwa", [
        ("Machiavelli · dwie depesze", "cyphersolver_submission_machiavelli_1510.md", "1510", "BNCF V/125, V/134", "check",
         [], "porównanie z wydaniem Fachard 2011"),
        ("Simon Dörffler", "dorffler_1689.md", "1689", "Riksarkivet", "partial", [], "fragment w liczbach"),
        ("Teodor Wessel", "wessel_1771.md", "1771", "AP Łódź", "partial", [], "niepewne uzupełnienia"),
    ]),
    ("Następne cele", [
        ("R5586 z Sarzany", "BLOCKED.md", "ok. 1464–68", "R5586", "queue", [], "CypherSolver ok. 85%; dziura w karcie"),
        ("Rodzina C (Brandolini)", "BLOCKED.md", "1453", "R5502–R5518", "queue", [], "CypherSolver ok. 65%; skany 200 dpi za słabe"),
        ("Antonio de Leyva, nomenklator", "leyva_1529.md", "1529", "R5482, R5485", "queue", [], "EXP41: oba listy przepisane; za mało tekstu, czeka na klucz"),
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
    return (f"{p:.0f}" if p == int(p) else f"{p:.1f}").replace(".", ",") + "%"


def bar_svg(p):
    fill = "#56d364" if p >= 99.95 else "#79c0ff" if p >= 95 else "#ff994e"
    w = round(84 * p / 100, 1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="156" height="22" viewBox="0 0 156 22">'
            f'<title>{pct_text(p)} słów przeczytanych</title>'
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
        lines += [f"### {section}", "", "| Dokument | Rok | Rekordy | Przeczytane słowa | Status | Uwagi |",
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
            f"**{letters} edycji listów szyfrowanych** · {full} przeczytanych w co najmniej 95% słów · "
            f"{verified} sprawdzone na skanach z drugą, niezależną transkrypcją.", "",
            "Pasek pokazuje, jaka część słów szyfru w naszej edycji czyta się jako sens. Słowa z luką (`[...]`) "
            "lub znakiem zapytania liczą się jako nieprzeczytane, a tekstu jawnego nie liczymy. Wartości znaków "
            "ustalone z sensu nie obniżają paska; wymienia je opis każdego listu. Status „Pełny odczyt” to odczyt "
            "jednego czytelnika; „Sprawdzone na skanach” znaczy, że znaki porównano z drugą, niezależną transkrypcją "
            "i każdą różnicę obejrzano na skanie ([EXP40](docs/sforza_second_check.md)).", ""]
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
