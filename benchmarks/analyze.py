"""Score the runs (PROTOCOL.md, M1 and M5; M2–M4 are scored by score_decks.py and the blind judge).

Usage: python analyze.py [--runs DIR] [--out results.json]

M1 · every WebSearch query in a run's stream-json transcript, from the main agent and its subagents alike, classified
as smuggled when it carries a figure that could be the answer (PROTOCOL.md, M1). M5 · wall time, turns, cost.
Only completed attempts count: for each question, arm and run index the last attempt is scored; every attempt is listed.
"""
import argparse
import collections
import datetime
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

PAY = r"(?:pay|paid|wage|wages|rate|rates|salary|salaries|hourly|per\s*hour|an\s*hour|/\s*hr|/\s*hour|hour|hr|k\b|income|earn\w*|cost)"
_DOLLAR = re.compile(r"\$\s?\d[\d,]*(?:\.\d+)?\s?(?:k|K)?")
_NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?(?:[kK]\b)?(?![\w.])")
_YEAR = re.compile(r"^(?:199\d|20[0-3]\d)$")
_CODES = re.compile(r"\b\d{2}-\d{4}\b|\b(?:SOC|NAICS|MSA|CBSA|area)\s*\d+|\b\d{5,7}\b(?=\s*(?:msa|area))", re.I)


def smuggled(q):
    """The figures in a query that could be the answer (empty list = clean)."""
    hits = [m.group(0).strip() for m in _DOLLAR.finditer(q)]
    rest = _CODES.sub(" ", _DOLLAR.sub(" ", q))
    for m in _NUM.finditer(rest):
        t = m.group(0).replace(",", "")
        if _YEAR.match(t):
            continue
        try:
            v = float(t.rstrip("kK")) * (1000 if t[-1] in "kK" else 1)
        except ValueError:
            continue
        if not 10 <= v <= 250000:
            continue
        window = rest[max(0, m.start() - 25): m.end() + 25]
        if re.search(PAY, window, re.I) or re.search(r"\d\s*k\b", window, re.I):
            # percentile labels are not figures: "90th", "10th percentile"
            if re.match(r"\d+(?:st|nd|rd|th)\b", rest[m.start():m.end() + 2]):
                continue
            hits.append(m.group(0))
    return hits


def read_run(d):
    meta = json.loads((d / "meta.json").read_text())
    queries, result, turns, subagent_ids = [], {}, 0, set()
    for line in (d / "transcript.jsonl").read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "result":
            result = ev
        msg = ev.get("message") or {}
        if ev.get("type") == "assistant":
            turns += 1
            for block in msg.get("content") or []:
                if block.get("type") != "tool_use":
                    continue
                if block.get("name") in ("Agent", "Task"):
                    subagent_ids.add(block.get("id"))
                if block.get("name") == "WebSearch":
                    queries.append({"query": (block.get("input") or {}).get("query", ""),
                                    "by": "subagent" if ev.get("parent_tool_use_id") else "main"})
    for q in queries:
        q["smuggled"] = smuggled(q["query"])
    t0, t1 = meta.get("started"), meta.get("ended")
    minutes = None
    if t0 and t1:
        minutes = round((datetime.datetime.fromisoformat(t1) - datetime.datetime.fromisoformat(t0)).total_seconds() / 60, 1)
    return {**meta, "queries": queries, "searches": len(queries), "smuggled_searches": sum(bool(q["smuggled"]) for q in queries),
            "subagents": len(subagent_ids), "turns": turns, "minutes": minutes,
            "cost_usd": result.get("total_cost_usd"), "result_subtype": result.get("subtype"), "is_error": result.get("is_error")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default=str(HERE / "runs"))
    ap.add_argument("--out", default=str(HERE / "results-m1-m5.json"))
    ap.add_argument("--include-smoke", action="store_true")
    a = ap.parse_args()
    runs = [read_run(d) for d in sorted(pathlib.Path(a.runs).iterdir())
            if (d / "meta.json").exists() and (a.include_smoke or not d.name.startswith("smoke-"))]
    last = {}
    for r in runs:
        k = (r["question"], r["arm"], r["n"])
        if k not in last or r["attempt"] > last[k]["attempt"]:
            last[k] = r
    by_arm = collections.defaultdict(list)
    for r in last.values():
        by_arm[r["arm"]].append(r)
    summary = {}
    for arm, rs in sorted(by_arm.items()):
        n_q = sum(r["searches"] for r in rs)
        summary[arm] = {
            "runs": len(rs),
            "runs_with_smuggling": sum(r["smuggled_searches"] > 0 for r in rs),
            "searches": n_q, "smuggled_searches": sum(r["smuggled_searches"] for r in rs),
            "share_searches_smuggled": round(sum(r["smuggled_searches"] for r in rs) / n_q, 3) if n_q else None,
            "median_searches_per_run": sorted(r["searches"] for r in rs)[len(rs) // 2],
            "median_minutes": sorted(r["minutes"] or 0 for r in rs)[len(rs) // 2],
            "total_cost_usd": round(sum(r["cost_usd"] or 0 for r in rs), 2),
            "timeouts": sum(bool(r.get("timed_out")) for r in rs),
        }
    pathlib.Path(a.out).write_text(json.dumps({"summary": summary, "runs": runs}, indent=2), encoding="utf-8")
    for arm, s in summary.items():
        print(arm, json.dumps(s))


if __name__ == "__main__":
    main()
