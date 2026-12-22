"""Write a new UTF-8 PRD snapshot. Run python3 prd.py --help for options."""

import argparse
import datetime as dt
import difflib
from pathlib import Path
import re


def version(value):
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(\.(0|[1-9][0-9]*))?", value):
        raise ValueError(f"Expected major.minor or major.minor.patch, got {value!r}")
    return tuple(int(n) for n in value.split(".")) + (0,) * (2 - value.count("."))


def filename(v):
    return f"PRD-v{v}.md"


def labels(lang):
    if lang == "zh":
        return ("本版变更", "累计版本记录", "文档", "产品", "日期", "状态", "较上版的变化", "原因", "依据与验证")
    return ("Revision", "Revision history", "Document", "Product", "Date", "Status",
            "Change from prior version", "Reason", "Evidence and verification")


def field(value):
    if not value or not value.strip() or any(c in value for c in "\r\n|"):
        raise ValueError("Fill all revision fields with single-line text without pipes.")
    return value.strip()


def render(body, lang, previous, entries):
    heading, sep, text = body.strip().partition("\n")
    lead, history, *columns = labels(lang)
    if not sep or not heading.startswith("# ") or not heading[2:].strip() or not text.strip():
        raise ValueError("The body needs a # title and full requirements.")
    if any(line.startswith(("## " + lead + " · ", "## " + history + " · "))
           for line in body.splitlines()):
        raise ValueError("Supply the requirements only. Revision headings are generated.")
    v, product, day, status, what, why, proof = entries[-1]
    prev = f"[v{previous}]({filename(previous)}) → " if previous else ""
    rows = []
    for entry in reversed(entries):
        item = entry[0]
        label = "v" + item if item == v else f"[v{item}]({filename(item)})"
        rows.append("| " + " | ".join([label, *entry[1:]]) + " |")
    return "\n".join([
        heading, "", f"## {lead} · {prev}v{v}", "",
        f"**{columns[1]} {product}**　·　{day}　·　{status}", "",
        f"- **{columns[4]}**　{what}", f"- **{columns[5]}**　{why}",
        f"- **{columns[6]}**　{proof}", "", text.strip(), "",
        f"## {history} · {len(rows)}", "",
        "| " + " | ".join(columns) + " |", "|" + "---|" * len(columns), *rows, ""
    ])


def read_chain(folder):
    """Reconstruct each header and table from its snapshot's first history row."""
    files = [(p.name[5:-3], p) for p in folder.glob("PRD-v*.md")]
    entries, lang, body = [], None, ""
    for v, path in sorted(files, key=lambda pair: version(pair[0])):
        src = path.read_text(encoding="utf-8")
        lang = lang or ("zh" if "\n## 本版变更 · " in src else "en")
        head = src.split("\n\n", 4)
        if len(head) != 5:
            raise ValueError(f"Invalid snapshot {path}")
        text, _, table = head[4].rpartition("\n\n## " + labels(lang)[1] + " · ")
        lines = table.splitlines()
        if len(lines) < 5 or not text:
            raise ValueError(f"Missing history or requirements in {path}")
        row = [field(c) for c in lines[4].strip("|").split("|")]
        if len(row) != 7 or row[0] != "v" + v:
            raise ValueError(f"Incorrect version row in {path}")
        prev = entries[-1][0] if entries else None
        if prev and version(v) <= version(prev):
            raise ValueError(f"Ambiguous version {v}")
        body = head[0] + "\n\n" + text
        entries.append([v, *row[1:]])
        if src != render(body, lang, prev, entries):
            raise ValueError(f"Inconsistent history, metadata or formatting in {path}")
    return body, lang, entries


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dir", type=Path, required=True, help="One feature per directory")
    p.add_argument("--check", action="store_true", help="Check the existing history and exit")
    p.add_argument("--version", help="Document number, e.g. 1.2 or 2.2.2")
    p.add_argument("--from", dest="base", help="Must match the latest document number exactly")
    p.add_argument("--date", default=dt.date.today().isoformat())
    p.add_argument("--lang", choices=("zh", "en"), help="Labels on the first snapshot, default zh")
    for key in ("product", "status", "what", "why", "evidence"):
        p.add_argument("--" + key)
    p.add_argument("--body", type=Path, help="Full Markdown body with title, first version only")
    p.add_argument("--replace", nargs=2, metavar=("OLD", "NEW"), action="append", default=[],
                   help="Replace one unique literal in the current body. Repeat for several edits.")
    p.add_argument("--dry-run", action="store_true", help="Show a unified diff without writing")
    a = p.parse_args()
    try:
        body, language, entries = read_chain(a.dir)
        prev = entries[-1][0] if entries else None
        if a.check:
            if not prev:
                raise ValueError("No snapshots found")
            print(f"OK · {len(entries)} snapshots · latest {filename(prev)}")
            return
        if not a.version or prev != a.base:
            raise ValueError(f"Supply --version. Expected --from {prev!r} (omit for first PRD).")
        if prev and version(a.version) <= version(prev):
            raise ValueError("Document version must increase.")
        version(a.version)
        lang = language or a.lang or "zh"
        if a.lang and a.lang != lang:
            raise ValueError("Keep the same history language.")
        date = dt.date.fromisoformat(a.date).isoformat()
        if prev and date < entries[-1][2]:
            raise ValueError("Revision predates the latest snapshot.")
        if prev is None:
            if not a.body or a.replace:
                raise ValueError("First version requires --body and no --replace.")
            body = a.body.read_text(encoding="utf-8")
        elif a.body:
            raise ValueError("Revise the previous body with --replace.")
        for old, new in a.replace:
            if not old or body.count(old) != 1 or old == new:
                raise ValueError("Each replacement needs exactly one match and a different value.")
            body = body.replace(old, new, 1)
        entries.append([a.version, field(a.product), date, field(a.status), field(a.what),
                        field(a.why), field(a.evidence)])
        result = render(body, lang, prev, entries)
        target = a.dir / filename(a.version)
        if a.dry_run:
            before = (a.dir / filename(prev)).read_text(encoding="utf-8") if prev else ""
            print("".join(difflib.unified_diff(before.splitlines(True), result.splitlines(True),
                                                filename(prev) if prev else "", target.name)))
            return
        a.dir.mkdir(parents=True, exist_ok=True)
        with target.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(result)
        print(target)
    except (ValueError, OSError) as error:
        p.error(str(error))


if __name__ == "__main__":
    main()
