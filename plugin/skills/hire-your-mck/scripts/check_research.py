"""Rules on how the evidence was gathered: intake (K) and search hygiene (Q).

check.py calls run() after its own rules. The Q rules come from Dan Shapiro's "search smuggling"
(https://www.danshapiro.com/blog/2026/12/search-smuggling/): an agent guesses the answer, then searches for
pages that agree, so every citation checks out but the sample was rigged. Citation checks (V-01–V-06) cannot
see that; only the queries can. The K rules make the skill ask for the user's questions, hypotheses and data
before it starts, without letting the user's hypotheses become the only ones tested.

Rules are documented in references/principles.md (sections K and Q) and references/research-hygiene.md.
"""
import datetime
import json
import pathlib
import re

DEEP, FULL = "deck_deep", "deck_detailed"

# Q-02: figures typed into a query
_CUR = re.compile(r"(?:[$€£¥₩]\s?\d[\d,]*(?:\.\d+)?(?:\s?(?:k|m|mm|bn|b|thousand|million|billion)\b)?"
                  r"|\b\d[\d,]*(?:\.\d+)?\s?(?:dollars?|usd|eur|euros?|pounds?|gbp)\b)", re.I)
_PCT = re.compile(r"\b\d+(?:\.\d+)?\s?(?:%|percent\b|per\s?cent\b|pct\b)", re.I)
_MULT = re.compile(r"\b\d+(?:\.\d+)?\s?(?:x|times)\b", re.I)
_BARE = re.compile(r"(?<![\w$€£¥₩.,-])\d[\d,]*(?:\.\d+)?(?![\w%.,-])")
_YEAR = re.compile(r"^(?:19|20)\d\d$")
_RIVAL = re.compile(r"\brival(?:s|ry|ries|ed|ing)?(?:['’]s?)?(?![\w])", re.I)
_RIVAL_FIX = {"rival": "competitor", "rivals": "competitors", "rival's": "competitor's", "rivals'": "competitors'",
              "rivalry": "competition", "rivalries": "competition", "rivaled": "matched", "rivaling": "matching",
              "rival'": "competitor's"}

# Q-03: a query or frame question that carries a conclusion
_STOP = {"the", "a", "an", "of", "to", "in", "on", "for", "and", "or", "with", "by", "at", "from", "as", "its", "their",
         "our", "we", "us", "it", "this", "that", "these", "those", "be", "has", "have", "had", "about", "into"}
_CLAIM = {"is", "are", "was", "were", "will", "would", "more", "less", "fewer", "higher", "lower", "better", "worse",
          "best", "worst", "grow", "grows", "growing", "grew", "decline", "declines", "declining", "declined", "lag",
          "lags", "lagging", "beat", "beats", "outperform", "outperforms", "underperform", "underperforms", "fail",
          "fails", "failing", "cause", "causes", "caused", "drive", "drives", "driven", "because", "than", "faster",
          "slower", "double", "doubled", "half", "most", "least", "rise", "rising", "rose", "fall", "falling", "fell",
          "only", "never", "always", "cannot", "must", "should", "lead", "leads", "loses", "losing", "wins", "winning",
          "cheaper", "larger", "smaller", "bigger", "weaker", "stronger", "hurts", "helps", "kills", "boosts"}
_LEADING = re.compile(r"\b(?:evidence|proof|proves|confirms?|showing|shows|show)\s+that\b|\breasons?\s+why\b"
                      r"|\bwhy\b.{0,60}\b(?:better|worse|declin\w*|grow\w*|fail\w*|lag\w*|los\w*|win\w*|beat\w*"
                      r"|outperform\w*|underperform\w*)\b", re.I)


def _tokens(text):
    return [w for w in re.findall(r"[a-z0-9]+(?:'[a-z]+)?", (text or "").lower()) if w not in _STOP]


def _grams(tokens, n=4):
    return {tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)}


def _claims(spec):
    """Every sentence that states a conclusion or a hypothesis: governing thought, exec summary, titles, hypotheses."""
    st = spec.get("storyline") or {}
    out = [st.get("governing_thought")]
    for it in st.get("exec_summary") or []:
        out.append(it.get("text"))
        out += [sp.get("text") for sp in it.get("sub_points") or []]
    out += [(s.get("lead_message") or {}).get("text") for s in spec.get("slides", [])]
    out += [n.get("hypothesis") for n in spec.get("issue_tree") or []]
    out += [h.get("text") for h in ((spec.get("intake") or {}).get("hypotheses") or [])]
    return [c for c in out if c]


def _conclusion_in(text, claim_grams):
    """The shared four-word run (with a claim word in it) or the leading phrase that makes text argue a point."""
    m = _LEADING.search(text or "")
    if m:
        return m.group(0)
    for g in _grams(_tokens(text)) & claim_grams:
        if _CLAIM & set(g):
            return " ".join(g)
    return None


def _url(u):
    u = re.sub(r"^https?://(www\.)?", "", (u or "").strip().lower())
    return u.split("#")[0].rstrip("/")


def _when(x):
    try:
        t = datetime.datetime.fromisoformat(str(x).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t.astimezone(datetime.timezone.utc).replace(tzinfo=None) if t.tzinfo else t


# K-07: colour contrast (same formula as renderer/tokens.py)
def _lum(hexc):
    r, g, b = (int(hexc.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b="#FFFFFF"):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def find_log_file(spec_path):
    """The hook's log for this deck: .hire-your-mck/search-log.jsonl next to the spec or in a folder above it."""
    here = pathlib.Path(spec_path).resolve().parent
    for d in [here, *here.parents][:6]:
        f = d / ".hire-your-mck" / "search-log.jsonl"
        if f.exists():
            return f
    return None


def run(spec, out, spec_path, value_in_excerpt):
    mode = spec.get("mode")
    dps = {d["id"]: d for d in spec.get("data_points", [])}
    srcs = {s["id"]: s for s in spec.get("sources", [])}
    tree = {n["id"]: n for n in spec.get("issue_tree") or []}
    intake = spec.get("intake") or {}
    declined = bool(str(intake.get("declined") or "").strip())
    research = spec.get("research") or {}
    log = research.get("log") or []
    frames = {f["id"]: f for f in research.get("frames") or []}
    by_id = {e["id"]: e for e in log}
    claim_grams = set().union(*[_grams(_tokens(c)) for c in _claims(spec)]) if _claims(spec) else set()

    # ---- K-01 key questions -------------------------------------------------------------------
    kq = intake.get("key_questions") or {}
    if mode in (DEEP, FULL) and not kq.get("primary") and not declined:
        out("K-01", "fail" if mode == DEEP else "warn",
            "no key questions: ask the user for the primary question the deck must answer and the secondary questions "
            "under it (intake.key_questions), with your drafts as a starting point (references/intake.md)")
    if mode == DEEP and kq.get("primary") and len(kq.get("secondary") or []) < 2:
        out("K-01", "warn", "fewer than 2 secondary questions; a deep deck answers the primary question through several")

    # ---- K-02 the user's hypotheses are tested, never the only ones ----------------------------
    hyps = intake.get("hypotheses") or []
    cut = set()
    for i, n in tree.items():
        p, seen = n, set()
        while p and p["id"] not in seen:
            seen.add(p["id"])
            if p.get("cut_reason"):
                cut.add(i)
                break
            p = tree.get(p.get("parent"))
    mapped = {h.get("node_id") for h in hyps if h.get("node_id")}
    user_n = [h["id"] for h in hyps if h["origin"] == "user"] + \
             [i for i, n in tree.items() if n.get("origin") == "user" and i not in cut and i not in mapped]
    other_n = [h["id"] for h in hyps if h["origin"] != "user"] + \
              [i for i, n in tree.items() if n.get("origin") in ("skill", "framework") and i not in cut and i not in mapped]
    if user_n and len(other_n) < len(user_n):
        out("K-02", "warn", f"{len(user_n)} hypothesis(es) from the user but only {len(other_n)} from the skill or a framework; "
            "add at least one alternative explanation for each, so the user's view is tested and does not set the limits of the search")
    for h in hyps:
        nid = h.get("node_id")
        if nid and nid not in tree:
            out("K-02", "fail", f"intake hypothesis {h['id']} names unknown issue-tree node {nid}")
        if mode == DEEP and h["origin"] == "user" and not nid and not h.get("note"):
            out("K-02", "warn", f"user hypothesis {h['id']} ('{h['text'][:40]}') is in no issue-tree node; add it to the tree or say in note why not")
    filled = [s for s in spec.get("slides", []) if s.get("role") == "content"]
    if filled and all(s.get("status") == "filled" for s in filled):
        for h in hyps:
            v = h.get("verdict") or ((tree.get(h.get("node_id")) or {}).get("finding") or {}).get("verdict")
            if h["origin"] == "user" and v in (None, "untested") and not h.get("note"):
                out("K-02", "warn", f"user hypothesis {h['id']} ('{h['text'][:40]}') has no verdict; record confirmed, revised or "
                    "refuted, or say in note why it could not be tested")

    # ---- K-03 data inventory ------------------------------------------------------------------
    inv = {x["id"]: x for x in intake.get("data_inventory") or []}
    if mode in (DEEP, FULL) and not inv and not declined:
        out("K-03", "fail" if mode == DEEP else "warn",
            "no data inventory: ask what data the user has (systems, exports, accounts, documents, people) and what else they "
            "could get, then list it in intake.data_inventory (references/intake.md)")
    if inv and not declined and all(x.get("kind") == "public" for x in inv.values()):
        out("K-03", "warn", "the inventory lists only public sources; ask about the user's own systems, exports, accounts and people")
    for x in inv.values():
        if x["status"] == "can_get" and not (x.get("how") and x.get("owner")):
            out("K-03", "warn", f"inventory {x['id']} ('{x['name'][:40]}') can be had but has no owner or how; say who gets it and how")
    for n in tree.values():
        for iid in (n.get("workplan") or {}).get("inventory_ids") or []:
            if iid not in inv:
                out("K-03", "fail", f"workplan of {n['id']} names unknown inventory entry {iid}")

    # ---- K-04 framework scan, K-05 issue identification, K-06 questionnaire (deck_deep) ---------
    if mode == DEEP:
        scan = spec.get("frameworks_scan") or []
        if not scan:
            out("K-04", "warn", "no frameworks_scan: check the problem against the frameworks in references/frameworks.md "
                "before settling the issue tree, so the tree is not the only lens")
        elif len(scan) < 3 or not any(f["applies"] for f in scan):
            out("K-04", "warn", f"frameworks_scan considers {len(scan)} framework(s), {sum(f['applies'] for f in scan)} applied; consider at least 3")
        for f in scan:
            bad = [x for x in f.get("node_ids") or [] if x not in tree]
            if bad:
                out("K-04", "fail", f"framework '{f['framework']}' names unknown node(s) {', '.join(bad)}")
        issues = spec.get("issues") or []
        if not issues:
            out("K-05", "warn", "no issues list: identify the issues (symptoms, causes, questions) before the problem definition and the tree")
        for it in issues:
            bad = [x for x in it.get("node_ids") or [] if x not in tree]
            if bad:
                out("K-05", "fail", f"issue {it['id']} names unknown node(s) {', '.join(bad)}")
            if it["status"] == "kept" and not it.get("node_ids"):
                out("K-05", "warn", f"issue {it['id']} ('{it['text'][:40]}') is kept but sits in no tree node; place it or mark it out_of_scope with a reason")
            if it["status"] in ("merged", "out_of_scope") and not it.get("reason"):
                out("K-05", "warn", f"issue {it['id']} is {it['status']} without a reason")
        qn = spec.get("questionnaire") or []
        asked = {i for q in qn for i in q.get("inventory_ids") or []}
        for q in qn:
            bad = [x for x in q.get("inventory_ids") or [] if x not in inv] + [x for x in q.get("node_ids") or [] if x not in tree]
            if bad:
                out("K-06", "fail", f"questionnaire {q['id']} names unknown id(s) {', '.join(bad)}")
        open_inv = [x["id"] for x in inv.values() if x["status"] in ("can_get", "unknown") and x["id"] not in asked]
        if open_inv:
            out("K-06", "warn", f"inventory entries {', '.join(open_inv[:6])} could still be had but no questionnaire item asks for them")

    # ---- K-07 client colours ------------------------------------------------------------------
    brand = (spec.get("meta") or {}).get("brand") or {}
    for role, need, use in (("primary", 4.5, "titles"), ("accent", 3.0, "highlights")):
        c = brand.get(role)
        if c and re.fullmatch(r"#[0-9A-Fa-f]{6}", c) and contrast(c) < need:
            out("K-07", "warn", f"brand {role} {c} reads at {contrast(c):.1f}:1 on white (needs {need:g}:1 for {use}); "
                "the renderer darkens it, so check the deck still looks like the client")

    # ---- Q-01 every search is on the record ---------------------------------------------------
    web = [s for s in srcs.values() if s.get("kind") == "web"]
    if web and mode in (DEEP, FULL, "single_slide"):
        if not log and not research.get("unlogged_reason"):
            out("Q-01", "fail" if mode == DEEP else "warn",
                f"{len(web)} web source(s) but no search log: run searchlog.py import, or record each query in research.log "
                "(references/research-hygiene.md)")
        if not log and research.get("unlogged_reason"):
            f = find_log_file(spec_path)
            if f and f.read_text(encoding="utf-8").strip():
                out("Q-01", "warn", f"unlogged_reason is set but {f} holds logged searches; import them with searchlog.py import")
    if log:
        traced = {_url(e.get("url")) for e in log if e.get("url")}
        traced |= {_url(u) for e in log for u in e.get("results") or []}
        fed = {dps[x].get("source_id") for e in log for x in e.get("data_points") or [] if x in dps}
        untraced = [s["id"] for s in web if _url(s.get("url")) not in traced and s["id"] not in fed]
        if untraced:
            out("Q-01", "warn", f"web source(s) {', '.join(untraced[:8])} appear in no logged search or fetch; "
                "log how they were found, or tag the search that found them with its data_points")
    for e in log:
        if e["tool"] == "search" and not str(e.get("query") or "").strip():
            out("Q-01", "fail", f"search {e['id']} has no query")
        bad = [x for x in e.get("data_points") or [] if x not in dps]
        if bad:
            out("Q-01", "fail", f"search {e['id']} names unknown data point(s) {', '.join(bad)}")
        if e.get("frame_id") and e["frame_id"] not in frames:
            out("Q-01", "fail", f"search {e['id']} names unknown frame {e['frame_id']}")

    # ---- Q-02 no guessed values, Q-03 no guessed conclusions ----------------------------------
    def figures(q):
        typed = [m.group(0) for r in (_CUR, _PCT, _MULT) for m in r.finditer(q)]
        rest = q
        for t in typed:
            rest = rest.replace(t, " ")
        bare = [m.group(0) for m in _BARE.finditer(rest) if not _YEAR.match(m.group(0).replace(",", ""))]
        return typed, bare

    def deck_value_in(text, values=None):
        for d in (values or dps.values()):
            v, unit = d["value"], d.get("unit", "")
            if isinstance(v, (int, float)) and value_in_excerpt(v, unit, text):
                return d["id"]
        return None

    for e in log:
        q = e.get("query") or ""
        if e["tool"] != "search" or not q or e.get("figure_ok"):
            continue
        typed, bare = figures(q)
        for t in typed:
            hit = deck_value_in(t)
            if hit:
                out("Q-02", "fail", f"search {e['id']} typed {t.strip()!r}, the value of {hit}: it searched for the answer it reports. "
                    f"Search for the data that measures it instead: \"{q[:70]}\"")
            else:
                out("Q-02", "warn", f"search {e['id']} has a figure in it ({t.strip()!r}); a guessed value filters the results "
                    f"toward it. Search for surveys, filings or data sets, or say why in figure_ok: \"{q[:70]}\"")
        for t in bare:
            try:
                num = float(t.replace(",", ""))
            except ValueError:
                continue
            if num >= 10 or num != int(num):
                hit = deck_value_in(t)
                if hit:
                    out("Q-02", "warn", f"search {e['id']} contains {t}, the value of {hit}; if that is the answer, it should not be in the query: \"{q[:70]}\"")
        c = _conclusion_in(q, claim_grams)
        if c:
            out("Q-03", "warn", f"search {e['id']} carries a conclusion ('{c}'); search for what would measure it, either way: \"{q[:70]}\"")
    for f in frames.values():
        c = _conclusion_in(f["question"], claim_grams)
        if c:
            out("Q-03", "warn", f"frame {f['id']} question argues a point ('{c}'); write what to measure, not what to find")

    # ---- Q-04 same frame for every unit, Q-05 frame before data -------------------------------
    norm = lambda t: re.sub(r"\s+", " ", (t or "").strip().lower())  # noqa: E731
    for f in frames.values():
        runs = [e for e in log if e.get("frame_id") == f["id"] and e["tool"] == "search"]
        units, tpls = f.get("units") or [], f.get("templates") or []
        if units and tpls:
            expected = {(u, norm(t.replace("{unit}", u))) for u in units for t in tpls}
            done = {(e.get("unit"), norm(e.get("query"))) for e in runs}
            done |= {(u, q_) for (u, q_) in expected if any(norm(e.get("query")) == q_ for e in runs)}
            missing = sorted(expected - done)
            if missing:
                out("Q-04", "warn", f"frame {f['id']}: {len(missing)} of {len(expected)} template runs missing, e.g. "
                    + "; ".join(f"'{q_}' ({u})" for u, q_ in missing[:3]) + ". Run every template for every unit, or the comparison is uneven")
            exp_q = {q_ for _, q_ in expected}
            off = [e["id"] for e in runs if norm(e.get("query")) not in exp_q]
            if off:
                out("Q-04", "warn", f"frame {f['id']}: search(es) {', '.join(off[:6])} match no template; add the query as a template "
                    "for every unit, or move it out of the frame")
        first = min((t for t in (_when(e.get("at")) for e in runs) if t), default=None)
        fixed = _when(f.get("fixed_at"))
        if first and fixed and fixed > first:
            out("Q-05", "warn", f"frame {f['id']} was fixed at {f['fixed_at']}, after its first search; write the frame before searching")
    for n in tree.values():
        fr = (n.get("workplan") or {}).get("frame")
        if fr and fr not in frames:
            out("Q-05", "fail", f"workplan of {n['id']} names unknown frame {fr}")
    if mode == DEEP and log:
        parents = {n.get("parent") for n in tree.values()}
        no_frame = [i for i, n in tree.items() if i not in parents and i not in cut and n.get("parent")
                    and not (n.get("workplan") or {}).get("frame")]
        if no_frame:
            out("Q-05", "warn", f"leaf(s) {', '.join(no_frame[:8])} have no research frame; give each a neutral question and "
                "search templates before collecting its data")

    # ---- LP: the research loop (loop.md, partner.md) -------------------------------------------
    loop = spec.get("loop") or {}
    its = spec.get("iterations") or []
    filled_deck = bool(filled) and all(s.get("status") == "filled" for s in filled)
    if mode in (DEEP, FULL) and filled_deck and not its and not loop.get("unrecorded_reason") and not spec.get("compile"):
        out("LP-01", "fail" if mode == DEEP else "warn",
            "no research loop recorded: test the hypotheses round by round with a partner review (loop.md) and record each round "
            "in iterations, before writing the storyline")
    if its:
        ns = [it["n"] for it in its]
        if ns != list(range(1, len(its) + 1)):
            out("LP-01", "fail", f"iterations are numbered {ns}; number the rounds 1, 2, 3 … in order")
        for it in its:
            for x in it.get("worked") or []:
                if x not in tree:
                    out("LP-04", "fail", f"round {it['n']} worked on unknown node {x}")
            for vc in it.get("verdict_changes") or []:
                if vc["node_id"] not in tree:
                    out("LP-04", "fail", f"round {it['n']} changes the verdict of unknown node {vc['node_id']}")
            pr = it["partner"]
            if mode == DEEP and len(pr.get("reviewers") or []) < 2:
                out("LP-02", "warn", f"round {it['n']}: a deep deck's partner is a panel of two (evidence and decision, partner.md)")
            if pr["go"] and any(m.get("status", "open") == "open" for m in pr["must"]):
                out("LP-02", "fail", f"round {it['n']}: the partner said go with a must-fix item still open")
        last = its[-1]
        open_must = [m["item"] for m in last["partner"]["must"] if m.get("status", "open") == "open"]
        reason, budget = loop.get("stop_reason"), loop.get("budget")
        if filled_deck and not reason:
            out("LP-03", "fail", "loop.stop_reason is missing: say whether the loop converged, ran out of budget, or the user stopped it")
        if reason == "converged":
            if last.get("verdict_changes"):
                out("LP-03", "fail", f"stop_reason is converged but round {last['n']} still changed {len(last['verdict_changes'])} verdict(s); run another round")
            if not last["partner"]["go"] or open_must:
                out("LP-03", "fail", "stop_reason is converged but the last partner review did not say go, or must-fix items are open")
        if reason == "budget" and budget and len(its) < budget:
            out("LP-03", "warn", f"stop_reason is budget but only {len(its)} of {budget} rounds ran")
        if budget and len(its) > budget + (loop.get("extended_by") or 0):
            out("LP-03", "warn", f"{len(its)} rounds against a budget of {budget}; record the user's extension in loop.extended_by")
        if reason in ("budget", "user") and open_must:
            out("LP-03", "warn", f"the loop stopped with {len(open_must)} must-fix item(s) open ({open_must[0][:50]}…); say on the last body "
                "slide or in the next steps what is not yet established")
        parents_ = {n.get("parent") for n in tree.values()}
        no_verdict = [i for i, n in tree.items() if i not in parents_ and i not in cut and not (n.get("finding") or {}).get("verdict")]
        if filled_deck and no_verdict:
            out("LP-04", "warn", f"hypothesis(es) {', '.join(no_verdict[:8])} ended the loop without a verdict; record inconclusive if that is the answer")

    # ---- CV: coverage, never cut the analysis short (comprehensive decks) ----------------------
    depth = (spec.get("meta") or {}).get("depth")
    if depth == "comprehensive" and mode in (DEEP, FULL):
        level = "fail"
        slides_all = spec.get("slides", [])

        def _refs(o, acc):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k == "data_ref" and isinstance(v, str):
                        acc.add(v)
                    elif k in ("data_refs", "derived_from") and isinstance(v, list):
                        acc.update(x for x in v if isinstance(x, str))
                    else:
                        _refs(v, acc)
            elif isinstance(o, list):
                for v in o:
                    _refs(v, acc)

        def _strings(o, acc):
            if isinstance(o, str):
                acc.append(o)
            elif isinstance(o, dict):
                for v in o.values():
                    _strings(v, acc)
            elif isinstance(o, list):
                for v in o:
                    _strings(v, acc)
        shown = set()
        _refs(slides_all, shown)
        _refs(spec.get("storyline") or {}, shown)
        stack = list(shown)
        while stack:
            d = dps.get(stack.pop())
            if not d:
                continue
            nxt = set(d.get("derived_from") or [])
            if d.get("calc"):
                nxt |= {t for t in re.findall(r"[A-Za-z0-9][A-Za-z0-9._-]*", d["calc"]) if t in dps}
            for x in nxt - shown:
                shown.add(x)
                stack.append(x)
        texts = []
        _strings(slides_all, texts)
        _strings(spec.get("storyline") or {}, texts)
        corpus = " \n ".join(texts)
        unshown = [i for i, d in dps.items() if i not in shown and not (isinstance(d.get("value"), (int, float))
                   and value_in_excerpt(d["value"], d.get("unit", ""), corpus))]
        if unshown:
            out("CV-01", level, f"{len(unshown)} data point(s) gathered but on no slide ({', '.join(unshown[:8])}{'…' if len(unshown) > 8 else ''}); "
                "never cut the analysis: show each in the main story or the appendix")
        on_slide = set()
        for s in slides_all:
            on_slide |= set(s.get("tree_node") if isinstance(s.get("tree_node"), list) else [s.get("tree_node")])
        parents = {n.get("parent") for n in tree.values()}
        leaves = [i for i, n in tree.items() if i not in parents and i not in cut]
        missing = [i for i in leaves if i not in on_slide]
        if missing:
            out("CV-02", level, f"hypothesis(es) {', '.join(missing[:8])} have no slide; every hypothesis tested, refuted ones included, "
                "gets its evidence on a slide (main story or appendix)")
        for f in spec.get("frameworks_scan") or []:
            if f.get("applies") and not f.get("node_ids"):
                out("CV-03", "warn", f"framework '{f['framework']}' applies but names no node; give its analysis a node and a slide")
        low = corpus.lower()
        for fr in (research.get("frames") or []):
            gone = [u for u in fr.get("units") or [] if u.lower() not in low]
            if gone:
                out("CV-04", "warn", f"frame {fr['id']}: unit(s) {', '.join(gone[:6])} were researched but appear on no slide; "
                    "show every unit compared, in the appendix if not in the main story")

    # ---- Q-06 corroborate without the value ---------------------------------------------------
    for d in dps.values():
        for c in d.get("corroboration") or []:
            sid = c.get("search_id")
            if not sid:
                if mode == DEEP and log:
                    out("Q-06", "warn", f"{d['id']}: corroboration from {c['source_id']} does not say which search found it (search_id)", d.get("slide_id"))
                continue
            e = by_id.get(sid)
            if not e:
                out("Q-06", "fail", f"{d['id']}: corroboration names unknown search {sid}", d.get("slide_id"))
                continue
            q = e.get("query") or ""
            typed, bare = figures(q)
            if any(value_in_excerpt(d["value"], d.get("unit", ""), t) for t in typed + bare):
                out("Q-06", "fail", f"{d['id']}: the search that found its second source ({sid}) contains the value itself; "
                    f"search for the measure, then compare: \"{q[:70]}\"", d.get("slide_id"))

    # ---- W-01 competitors, not rivals ---------------------------------------------------------
    def _texts(o, acc):
        if isinstance(o, str):
            acc.append(o)
        elif isinstance(o, dict):
            for v in o.values():
                _texts(v, acc)
        elif isinstance(o, list):
            for v in o:
                _texts(v, acc)
    places = [(s.get("id"), s) for s in spec.get("slides", [])] + [(None, spec.get("storyline") or {})]
    for sid, obj in places:
        acc = []
        _texts(obj, acc)
        hits = sorted({m.group(0) for t in acc for m in _RIVAL.finditer(t)}, key=str.lower)
        if hits:
            fix = ", ".join(f"'{h}' → '{_RIVAL_FIX.get(h.lower().replace('’', chr(39)), 'competitor')}'" for h in hits)
            out("W-01", "fail", f"{'storyline' if sid is None else 'slide'} says {fix}; "
                "call them competitors and the force competition", sid)
