"""Tests for the K (intake, front end) and Q (search hygiene) rules and for searchlog.py.

Usage: python tools/spec/test_research_rules.py      (needs jsonschema, like check.py)
Each case writes a variant of an example deck, runs check.py on it and asserts which rules fire.
"""
import copy
import json
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CHECK, LOG = HERE / "check.py", HERE / "searchlog.py"
BASE_FULL = json.loads((ROOT / "renderer/examples/cobalt-ledger.json").read_text(encoding="utf-8"))
BASE_DEEP = json.loads((ROOT / "renderer/examples/cobalt-ledger-deep.json").read_text(encoding="utf-8"))
TMP = pathlib.Path(tempfile.mkdtemp(prefix="hymck-test-"))
failures = []


def check(spec, name, folder=None):
    d = folder or TMP
    p = d / f"{name}.json"
    p.write_text(json.dumps(spec, indent=2), encoding="utf-8")
    r = subprocess.run([sys.executable, "-B", str(CHECK), str(p)], capture_output=True, text=True)
    hits = []
    for line in r.stdout.splitlines():
        if line.startswith("[FAIL]") or line.startswith("[WARN]"):
            hits.append((line[1:5].strip().lower(), line[7:15].strip(), line))
    if r.returncode not in (0, 1) or "Traceback" in r.stderr:
        failures.append(f"{name}: check.py crashed: {r.stderr[-400:]}")
    return hits


def expect(name, hits, rule, status, present=True, contains=None):
    found = [h for h in hits if h[1] == rule and h[0] == status and (contains is None or contains in h[2])]
    if bool(found) != present:
        failures.append(f"{name}: expected {rule} {status}{' containing ' + repr(contains) if contains else ''} "
                        f"{'to fire' if present else 'not to fire'}; got: " + " | ".join(h[2][:120] for h in hits if h[1][0] in "KQCLW"))


def with_log(base, entries, frames=None):
    s = copy.deepcopy(base)
    s["research"] = {"log": entries, **({"frames": frames} if frames else {})}
    return s


pct = next(d for d in BASE_FULL["data_points"] if d.get("unit") == "%" and 0.01 < d["value"] < 1)
pct_txt = f"{pct['value'] * 100:g}%"

# ---- Q-02 guessed values ------------------------------------------------------------------------
h = check(with_log(BASE_FULL, [{"id": "q1", "tool": "search", "query": f"small firms using AI {pct_txt} accounting"}]), "q02_deck_value")
expect("q02_deck_value", h, "Q-02", "fail")
h = check(with_log(BASE_FULL, [{"id": "q1", "tool": "search", "query": "accounting software price $1,234 per month"}]), "q02_other_figure")
expect("q02_other_figure", h, "Q-02", "warn")
expect("q02_other_figure", h, "Q-02", "fail", present=False)
h = check(with_log(BASE_FULL, [{"id": "q1", "tool": "search", "query": "IRS form 1120 small business filings 2025",
                                 "figure_ok": "form number, not a value"}]), "q02_figure_ok")
expect("q02_figure_ok", h, "Q-02", "warn", present=False)
h = check(with_log(BASE_FULL, [{"id": "q1", "tool": "search", "query": "business trends outlook survey AI use by firm size 2026"}]), "q02_clean")
expect("q02_clean", h, "Q-02", "warn", present=False)
expect("q02_clean", h, "Q-03", "warn", present=False)

# ---- Q-03 guessed conclusions ---------------------------------------------------------------------
h = check(with_log(BASE_FULL, [{"id": "q1", "tool": "search", "query": "cobalt ledger should launch its AI package now"}]), "q03_title")
expect("q03_title", h, "Q-03", "warn")
h = check(with_log(BASE_FULL, [{"id": "q1", "tool": "search", "query": "evidence that small firms adopt AI slowly"}]), "q03_leading")
expect("q03_leading", h, "Q-03", "warn")

# ---- Q-04 same templates for every unit, Q-05 frame before data -----------------------------------
frame = {"id": "f1", "question": "How much do firms of each size spend on accounting software?", "units": ["small", "large"],
         "templates": ["{unit} business accounting software spending survey", "{unit} firms finance software budget statistics"],
         "fixed_at": "2026-12-10T10:00:00Z"}
log = [{"id": "q1", "tool": "search", "query": "small business accounting software spending survey", "frame_id": "f1", "unit": "small",
        "at": "2026-12-10T10:05:00Z"},
       {"id": "q2", "tool": "search", "query": "small firms finance software budget statistics", "frame_id": "f1", "unit": "small",
        "at": "2026-12-10T10:06:00Z"},
       {"id": "q3", "tool": "search", "query": "large business accounting software spending survey", "frame_id": "f1", "unit": "large",
        "at": "2026-12-10T10:07:00Z"},
       {"id": "q4", "tool": "search", "query": "enterprise accounting software review", "frame_id": "f1", "unit": "large",
        "at": "2026-12-10T10:08:00Z"}]
h = check(with_log(BASE_FULL, log, [frame]), "q04_uneven")
expect("q04_uneven", h, "Q-04", "warn", contains="template runs missing")
expect("q04_uneven", h, "Q-04", "warn", contains="match no template")
expect("q04_uneven", h, "Q-05", "warn", present=False)
late = dict(frame, fixed_at="2026-12-10T11:00:00Z")
h = check(with_log(BASE_FULL, log, [late]), "q05_late_frame")
expect("q05_late_frame", h, "Q-05", "warn")

# ---- Q-06 corroboration without the value ---------------------------------------------------------
s = with_log(BASE_FULL, [{"id": "q1", "tool": "search", "query": f"{pct_txt} of small firms use AI"}])
d = next(x for x in s["data_points"] if x["id"] == pct["id"])
other = next(x["id"] for x in s["sources"] if x["id"] != d["source_id"] and x["kind"] == "web")
d["corroboration"] = [{"source_id": other, "value": pct["value"], "excerpt": f"about {pct_txt} of firms", "search_id": "q1",
                       "note": "test"}]
h = check(s, "q06_value_in_search")
expect("q06_value_in_search", h, "Q-06", "fail")

# ---- Q-01 the log exists --------------------------------------------------------------------------
nolog = copy.deepcopy(BASE_FULL); nolog.pop("research", None)
expect("q01_full", check(nolog, "q01_full"), "Q-01", "warn", contains="no search log")
nolog_deep = copy.deepcopy(BASE_DEEP); nolog_deep.pop("research", None)
expect("q01_deep", check(nolog_deep, "q01_deep"), "Q-01", "fail")
folder = TMP / "with-logfile"; (folder / ".hire-your-mck").mkdir(parents=True)
(folder / ".hire-your-mck" / "search-log.jsonl").write_text('{"tool": "search", "query": "x"}\n')
expect("q01_reason_but_file", check(BASE_FULL, "q01_reason_but_file", folder), "Q-01", "warn", contains="holds logged searches")

# ---- K rules ------------------------------------------------------------------------------------
noint = copy.deepcopy(BASE_FULL); noint.pop("intake")
h = check(noint, "k_missing_full")
expect("k_missing_full", h, "K-01", "warn"); expect("k_missing_full", h, "K-03", "warn")
noint_deep = copy.deepcopy(BASE_DEEP); noint_deep.pop("intake")
h = check(noint_deep, "k_missing_deep")
expect("k_missing_deep", h, "K-01", "fail"); expect("k_missing_deep", h, "K-03", "fail")
dec = copy.deepcopy(noint_deep); dec["intake"] = {"declined": "the CEO wants the drafts used as they are"}
h = check(dec, "k_declined")
expect("k_declined", h, "K-01", "fail", present=False); expect("k_declined", h, "K-03", "fail", present=False)
s = copy.deepcopy(BASE_FULL)
s["intake"]["hypotheses"] = [{"id": "h1", "text": "Small firms wait because AI is too expensive", "origin": "user"},
                             {"id": "h2", "text": "Small firms wait until their accountant adopts AI", "origin": "user"}]
expect("k02_no_alternatives", check(s, "k02_no_alternatives"), "K-02", "warn", contains="alternative")
s["intake"]["hypotheses"] += [{"id": "h3", "text": "Small firms wait because they cannot see where AI fits", "origin": "skill",
                               "verdict": "confirmed"},
                              {"id": "h4", "text": "Small firms wait because their software has no AI yet", "origin": "framework",
                               "verdict": "revised"}]
h = check(s, "k02_alternatives")
expect("k02_alternatives", h, "K-02", "warn", present=False, contains="alternative")
expect("k02_alternatives", h, "K-02", "warn", contains="no verdict")
# ---- W-01 competitors, not rivals --------------------------------------------------------------
expect("w01_clean", check(BASE_FULL, "w01_clean"), "W-01", "fail", present=False)
s = copy.deepcopy(BASE_FULL)
c = next(x for x in s["slides"] if x.get("role") == "content")
c["speaker_notes"] = "Two rivals cut price; rivalry is rising. Arrival times are flat."
h = check(s, "w01_rivals")
expect("w01_rivals", h, "W-01", "fail", contains="'rivals' → 'competitors'")
expect("w01_rivals", h, "W-01", "fail", contains="'rivalry' → 'competition'")
expect("w01_rivals", h, "W-01", "fail", contains="arrival", present=False)
s = copy.deepcopy(BASE_FULL); s["meta"]["brand"] = {"primary": "#0B3D91", "accent": "#FFD700"}
h = check(s, "k07_light_accent")
expect("k07_light_accent", h, "K-07", "warn", contains="accent")
s["meta"]["brand"]["accent"] = "#C8102E"
expect("k07_ok", check(s, "k07_ok"), "K-07", "warn", present=False)
s = copy.deepcopy(BASE_DEEP); s.pop("frameworks_scan")
expect("k04_missing", check(s, "k04_missing"), "K-04", "warn")
s = copy.deepcopy(BASE_DEEP); s["issues"][0]["node_ids"] = ["nope"]
expect("k05_unknown", check(s, "k05_unknown"), "K-05", "fail")

# ---- LP rules: the research loop ----------------------------------------------------------------
s = copy.deepcopy(BASE_DEEP); s.pop("loop")
expect("lp01_deep_missing", check(s, "lp01_deep_missing"), "LP-01", "fail")
s = copy.deepcopy(BASE_FULL); s.pop("loop")
expect("lp01_full_missing", check(s, "lp01_full_missing"), "LP-01", "warn")


def with_loop(rounds, stop="converged", budget=3):
    s = copy.deepcopy(BASE_FULL)
    s.pop("loop")
    s["issue_tree"] = [
        {"id": "n1", "code": "1", "hypothesis": "Small firms will adopt AI inside the accounting tool they already use", "origin": "skill",
         "workplan": {"question": "How far have small firms adopted AI?", "kill_if": "adoption under 5% with no plans"},
         "finding": {"verdict": "confirmed", "confidence": "high", "note": "survey", "would_change": "a newer survey wave"}},
        {"id": "n2", "code": "2", "hypothesis": "Price is what holds small firms back", "origin": "user",
         "finding": {"verdict": "refuted", "confidence": "medium", "note": "fit, not price", "would_change": "a price test"}},
        {"id": "n3", "code": "3", "hypothesis": "Competing platforms already include AI in the plan price", "origin": "framework",
         "finding": {"verdict": "confirmed", "confidence": "high", "note": "pricing pages", "would_change": "a separate AI fee"}}]
    s["loop"] = {"budget": budget, "stop_reason": stop}
    s["iterations"] = rounds
    return s


ok_round = {"n": 1, "worked": ["n1", "n2"], "searches": 5, "verdict_changes": [{"node_id": "n2", "from": "open", "to": "refuted"}],
            "partner": {"go": False, "must": [{"item": "test the fit alternative", "status": "done"}]}}
final = {"n": 2, "worked": ["n1"], "searches": 2, "verdict_changes": [], "partner": {"go": True, "must": []}}
h = check(with_loop([ok_round, final]), "lp_clean")
for r in ("LP-01", "LP-02", "LP-03", "LP-04", "schema"):
    expect("lp_clean", h, r, "fail", present=False)
h = check(with_loop([ok_round]), "lp03_not_converged")
expect("lp03_not_converged", h, "LP-03", "fail", contains="still changed")
bad = dict(final, partner={"go": True, "must": [{"item": "second source for adoption", "status": "open"}]})
h = check(with_loop([ok_round, bad]), "lp02_go_with_open_must")
expect("lp02_go_with_open_must", h, "LP-02", "fail")
h = check(with_loop([ok_round, dict(final, n=3)]), "lp01_numbering")
expect("lp01_numbering", h, "LP-01", "fail", contains="numbered")
h = check(with_loop([ok_round, final, dict(final, n=3), dict(final, n=4)], budget=2), "lp03_over_budget")
expect("lp03_over_budget", h, "LP-03", "warn", contains="budget of 2")

# ---- CV rules: never cut the analysis short (comprehensive decks only) ---------------------------
s = copy.deepcopy(BASE_DEEP)
h = check(s, "cv_not_comprehensive")
for r in ("CV-01", "CV-02", "CV-03", "CV-04"):
    expect("cv_not_comprehensive", h, r, "fail", present=False)
    expect("cv_not_comprehensive", h, r, "warn", present=False)
s["meta"]["depth"] = "comprehensive"
s["data_points"].append({"id": "orph1", "slide_id": s["data_points"][0]["slide_id"], "label": "Gathered and never shown",
                         "value": 987654, "unit": "firms", "period": "2025", "source_id": s["data_points"][0]["source_id"],
                         "excerpt": "987,654 firms", "locator": "test"})
s["research"] = {"unlogged_reason": "test deck built before search logging existed",
                 "frames": [{"id": "fu", "question": "How does adoption differ by region?", "units": ["Atlantis"], "fixed_at": "2026-12-10T00:00:00Z"}]}
leaf = next(n for n in s["issue_tree"] if n.get("parent") and not any(m.get("parent") == n["id"] for m in s["issue_tree"]))
for sl in s["slides"]:
    tn = sl.get("tree_node")
    if tn == leaf["id"] or (isinstance(tn, list) and leaf["id"] in tn):
        sl.pop("tree_node")
h = check(s, "cv_comprehensive")
expect("cv_comprehensive", h, "CV-01", "fail", contains="orph1")
expect("cv_comprehensive", h, "CV-02", "fail", contains=leaf["id"])
expect("cv_comprehensive", h, "CV-04", "warn", contains="Atlantis")
expect("cv_comprehensive", h, "L-01", "warn", present=False)

# ---- clean examples stay clean --------------------------------------------------------------------
for ex in sorted((ROOT / "renderer/examples").glob("*.json")):
    r = subprocess.run([sys.executable, "-B", str(CHECK), str(ex)], capture_output=True, text=True)
    if r.returncode != 0:
        failures.append(f"example {ex.name} fails check.py")

# ---- searchlog.py --------------------------------------------------------------------------------
deck = TMP / "deck"; (deck / "sub").mkdir(parents=True)
subprocess.run([sys.executable, "-I", str(LOG), "start", str(deck)], capture_output=True, check=True)
hook = {"session_id": "s", "cwd": str(deck / "sub"), "tool_name": "WebSearch", "tool_use_id": "t1",
        "tool_input": {"query": "dentist austin"}, "tool_response": {"results": [{"url": "https://example.org/a"}]}}
subprocess.run([sys.executable, "-I", str(LOG), "hook"], input=json.dumps(hook), text=True, check=True)
outside = dict(hook, cwd=str(TMP), tool_use_id="t2")
subprocess.run([sys.executable, "-I", str(LOG), "hook"], input=json.dumps(outside), text=True, check=True)
r = subprocess.run([sys.executable, "-I", str(LOG), "hook"], input="not json", text=True)
if r.returncode != 0:
    failures.append("hook must exit 0 on bad input")
lines = (deck / ".hire-your-mck" / "search-log.jsonl").read_text().splitlines()
if len(lines) != 1 or json.loads(lines[0]).get("results") != ["https://example.org/a"]:
    failures.append(f"hook logged {len(lines)} lines; expected 1 with its result URL")
if (TMP / ".hire-your-mck").exists():
    failures.append("hook wrote outside a folder where logging is on")
spec_p = deck / "spec.json"; spec_p.write_text(json.dumps(BASE_FULL), encoding="utf-8")
for _ in range(2):
    subprocess.run([sys.executable, "-I", str(LOG), "import", str(spec_p), "--write"], capture_output=True, check=True)
got = json.loads(spec_p.read_text())["research"]["log"]
if [e["id"] for e in got] != ["q1"] or got[0]["query"] != "dentist austin":
    failures.append(f"import should add one entry once; got {got}")

if failures:
    print("\n".join("FAIL " + f for f in failures))
    sys.exit(1)
print(f"all research-rule tests passed ({TMP})")
