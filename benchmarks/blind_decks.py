"""Turn each run's deck into anonymised text for the blind review (PROTOCOL.md, M2–M4).

Usage: python blind_decks.py [--runs DIR] [--out blind/]   (needs python-pptx; run with .venv/bin/python)

For every scored run: the first .pptx under work/ is read slide by slide (titles, text, tables, chart categories and
values, notes), plus the text of any .xlsx beside it, then scrubbed of traces that would reveal the arm (skill and
theme names, rule codes, workbook sheet names, file names). Each deck gets a random letter; the key is written to
blind/key.json, which the judge never sees.
"""
import argparse
import json
import pathlib
import random
import re

from pptx import Presentation
from pptx.util import Emu  # noqa: F401

HERE = pathlib.Path(__file__).resolve().parent
SCRUB = [
    (r"hire[- ]your[- ]mck", "[skill]"), (r"\b(?:check|verify|render|searchlog)\.py\b", "[script]"),
    (r"\b(?:[ABDGKLPQTV]|CP|DA|MK|MP|OC|IO|CC|LS|FT|DN|VN)-\d{2}\b", "[rule]"), (r"\bILLUSTRATIVE — DATA NEEDED\b", "[sticker]"),
    (r"\b(?:navy|crimson|forest|mono|vivid|slate|terracotta) theme\b", "[theme]"), (r"\bstoryline spec\b", "[spec]"),
    (r"\bsearch[- ]smuggling\b", "[method]"), (r"\bresearch[- ]hygiene\b", "[method]"), (r"\bClaude\b", "[assistant]"),
]


def scrub(t):
    for pat, rep in SCRUB:
        t = re.sub(pat, rep, t, flags=re.I)
    return t


def deck_text(pptx_path):
    prs = Presentation(str(pptx_path))
    out = []
    for i, slide in enumerate(prs.slides, start=1):
        lines = []
        for sh in slide.shapes:
            if sh.has_text_frame and sh.text_frame.text.strip():
                lines.append(sh.text_frame.text.strip())
            if getattr(sh, "has_table", False) and sh.has_table:
                for row in sh.table.rows:
                    lines.append(" | ".join(c.text.strip() for c in row.cells))
            if getattr(sh, "has_chart", False) and sh.has_chart:
                ch = sh.chart
                try:
                    cats = list(ch.plots[0].categories)
                except Exception:  # noqa: BLE001
                    cats = []
                for s in ch.series:
                    try:
                        vals = list(s.values)
                    except Exception:  # noqa: BLE001
                        vals = []
                    lines.append(f"[chart series {s.name!r}] " + "; ".join(f"{c}: {v}" for c, v in zip(cats, vals)))
            if sh.shape_type == 6:  # group
                for sub in sh.shapes:
                    if sub.has_text_frame and sub.text_frame.text.strip():
                        lines.append(sub.text_frame.text.strip())
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
            lines.append("[notes] " + slide.notes_slide.notes_text_frame.text.strip())
        out.append(f"## Slide {i}\n" + "\n".join(lines))
    return "\n\n".join(out)


def xlsx_text(path, limit=12000):
    try:
        import openpyxl
        wb = openpyxl.load_workbook(str(path), data_only=True, read_only=True)
    except Exception:  # noqa: BLE001
        return ""
    rows = []
    for ws in wb.worksheets:
        rows.append("### sheet")  # sheet names reveal the arm; they are dropped
        for r in ws.iter_rows(values_only=True):
            cells = [str(c) for c in r if c not in (None, "")]
            if cells:
                rows.append(" | ".join(cells))
    return "\n".join(rows)[:limit]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default=str(HERE / "runs"))
    ap.add_argument("--out", default=str(HERE / "blind"))
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(exist_ok=True)
    runs = {}
    for d in sorted(pathlib.Path(a.runs).iterdir()):
        if not (d / "meta.json").exists() or d.name.startswith("smoke-"):
            continue
        m = json.loads((d / "meta.json").read_text())
        k = (m["question"], m["arm"], m["n"])
        if k not in runs or m["attempt"] > runs[k][1]["attempt"]:
            runs[k] = (d, m)
    letters = [f"D{i:02d}" for i in range(1, len(runs) + 1)]
    random.Random(a.seed).shuffle(letters)
    key = {}
    for (k, (d, m)), letter in zip(sorted(runs.items()), letters):
        decks = sorted((d / "work").rglob("*.pptx"), key=lambda p: (len(p.parts), str(p)))
        books = [p for p in (d / "work").rglob("*.xlsx")]
        body = deck_text(decks[0]) if decks else "(no deck was produced)"
        extra = ("\n\n# Supporting workbook\n" + xlsx_text(books[0])) if books else ""
        (out / f"{letter}.md").write_text(scrub(f"# Deck {letter} · question {m['question']}\n\n{body}{extra}"), encoding="utf-8")
        key[letter] = {"run": d.name, "question": m["question"], "arm": m["arm"], "n": m["n"], "deck": str(decks[0].name) if decks else None}
    (out / "key.json").write_text(json.dumps(key, indent=2))
    print(f"{len(key)} decks written to {out}; key in key.json (do not show the judge)")


if __name__ == "__main__":
    main()
