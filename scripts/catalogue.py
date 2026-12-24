"""Build the public letter index using only Markdown and its bibliographic labels."""
import argparse
import hashlib
import html
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
START, END = "<!-- catalogue:start -->", "<!-- catalogue:end -->"
OLD = ("<!-- reading-status:start -->", "<!-- reading-status:end -->")


def region(text, markers):
    a, b = markers
    if text.count(a) != 1 or text.count(b) != 1 or text.index(a) >= text.index(b):
        raise ValueError(f"Expected one ordered pair of {a} and {b}")
    return text.split(a, 1)[1].split(b, 1)[0]


def pct_badge(root, pct_str):
    """Return a compact inline SVG badge Markdown snippet when a matching asset exists."""
    if not pct_str:
        return ""
    s = pct_str.strip()
    if s == "partial":
        rel = "assets/progress/mpartial.svg"
        return f" ![partial]({rel})" if (root / rel).is_file() else ""
    m = re.fullmatch(r"(\d+(?:\.\d+)?)%", s)
    if not m:
        return ""
    val = float(m[1])
    code = f"m{int(round(val * 10)):04d}.svg"
    rel = f"assets/progress/{code}"
    if (root / rel).is_file():
        label = f"{int(val)}%" if val == int(val) else f"{val:.1f}%"
        return f" ![{label}]({rel})"
    return ""


def published(text):
    """Reuse the existing edition titles and read shares. Planned work stays in the detailed register."""
    rows = []
    for line in region(text, OLD).splitlines():
        if not line.startswith("| ["):
            continue
        link, date, _, words_read, status, _ = [s.strip() for s in line.strip("|").split("|", 5)]
        if "assets/status/queue.svg" in status:
            continue
        match = re.fullmatch(r"\[(.+)\]\((docs/[^)]+\.md)\)", link)
        if not match:
            raise ValueError(f"Unknown register link {link!r}")
        title, path = match.groups()
        pm = re.search(r"!\[(\d+(?:\.\d+)?%)\]\(assets/progress/p\d+\.svg\)", words_read)
        if pm:
            pct = pm[1]
        elif path == "docs/cyphersolver_submission_machiavelli_1510.md":
            pct = "94.8%"
        elif "assets/status/partial.svg" in status:
            pct = "partial"
        else:
            pct = ""
        rows.append((date, title, path, pct))
    if not rows:
        raise ValueError("The published register is empty")
    return rows


def escape(s):
    return re.sub(r"([\\\[\]*_~|!#\x60])", r"\\\1", html.escape(s, quote=False))


def additions(root):
    folder = root / "docs" / "letters"
    for file in sorted(folder.rglob("*.md")):
        if file.name.lower() == "readme.md" or file.name.startswith("."):
            continue
        if file.is_symlink() or not file.resolve().is_relative_to(folder.resolve()):
            raise ValueError(f"Expected a local document: {file}")
        lines = file.read_text(encoding="utf-8-sig").splitlines()[:30]
        title = next((s[2:].strip() for s in lines if s.startswith("# ")), "")
        title = title or file.stem.replace("_", " ").replace("-", " ").strip()
        label = next((s for s in lines if s.startswith("<!-- year:")), None)
        if label is not None:
            m = re.fullmatch(r"<!-- year:\s*(\d{4}|undated)\s*-->", label)
            if not m:
                raise ValueError(f"Invalid year comment in {file}")
            date = m[1]
        else:
            m = re.match(r"(\d{4})(?!\d)", file.stem)
            date = m[1] if m else "undated"
        read_lbl = next((s for s in lines if s.startswith("<!-- read:")), None)
        pct = ""
        if read_lbl is not None:
            rm = re.fullmatch(r"<!-- read:\s*(\d+(?:\.\d+)?%)\s*-->", read_lbl)
            if not rm:
                raise ValueError(f"Invalid read comment in {file}")
            pct = rm[1]
        yield date, escape(title), file.relative_to(root).as_posix(), pct


def year(date):
    m = re.search(r"\d{4}", date)
    return int(m[0]) if m else 10000


def catalogue(root, text):
    entries = published(text)
    paths = {path for _, _, path, _ in entries}
    entries.extend(row for row in additions(root) if row[2] not in paths)
    groups = {}
    for date, title, path, pct in sorted(entries, key=lambda x: (year(x[0]), x[1].casefold(), x[2])):
        if not (root / path).is_file():
            raise ValueError(f"Missing publication: {path}")
        y = year(date)
        group = f"{y // 100 * 100}s" if y != 10000 else "Undated"
        label = f"**{date}** · " if y != 10000 else ""
        badge = pct_badge(root, pct)
        groups.setdefault(group, []).append(f"- {label}[{title}]({quote(path)}){badge}")
    nav = " · ".join(f"[{g}](#{g.lower()})" for g in groups)
    lines = [START, "", f"**{len(entries)} catalogue entries** · {nav}", ""]
    for group, links in groups.items():
        lines.extend([f"### {group}", "", *links, ""])
    return "\n".join([*lines, END])


def render(root):
    readme = root / "README.md"
    text = readme.read_text(encoding="utf-8")
    region(text, (START, END))
    result = text[:text.index(START)] + catalogue(root, text) + text[text.index(END)+len(END):]
    manifest = root / "MANIFEST.sha256"
    digest = hashlib.sha256(result.encode()).hexdigest()
    updated, count = re.subn(r"(?m)^[0-9a-f]{64}  README\.md$", f"{digest}  README.md",
                             manifest.read_text(encoding="utf-8"))
    if count != 1:
        raise ValueError("Expected one README.md checksum")
    return {readme: result, manifest: updated}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, content in render(ROOT).items():
        if path.read_text(encoding="utf-8") != content:
            if args.check:
                raise SystemExit(f"Run python scripts/catalogue.py to refresh {path.name}")
            path.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
