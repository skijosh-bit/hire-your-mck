"""Search log: a receipt for every search, so the queries can be checked, not only the citations (Q-01–Q-06).

Usage:
  python searchlog.py start [DIR]                 turn logging on for DIR (default: current folder)
  python searchlog.py hook                        Claude Code PostToolUse hook: reads the hook JSON on stdin
  python searchlog.py add --query "..." [--url U] [--tool search|fetch|api|other] [--by WHO] [--note N] [--dir DIR]
  python searchlog.py import SPEC [--log FILE] [--write]   merge the log into SPEC's research.log

`start` creates DIR/.hire-your-mck/search-log.jsonl. From then on the plugin's hook appends one line per WebSearch
or WebFetch run in that folder or below it, by the main session or a subagent; outside such a folder it does nothing.
Where there are no hooks (claude.ai, other agents), run `add` after each search, or write research.log by hand.
`import` copies new lines into the spec (ids q1, q2, ...) and keeps what is already there, including the
frame_id, unit, purpose and data_points you added to earlier entries. Standard library only.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

DIRNAME, FILENAME = ".hire-your-mck", "search-log.jsonl"
KEEP = ("at", "tool", "query", "url", "results", "session", "tool_use_id", "by", "note")


def _now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def find_log(start, levels=6, down=True):
    """The log for this folder: in it or a folder above it; failing that, one folder below it (a log started in
    output/ while the session works in the folder above)."""
    here = pathlib.Path(start).resolve()
    for d in [here, *here.parents][:levels + 1]:
        f = d / DIRNAME / FILENAME
        if f.exists():
            return f
    if down and here.is_dir():
        try:
            for sub in sorted(x for x in here.iterdir() if x.is_dir() and not x.name.startswith(".")):
                f = sub / DIRNAME / FILENAME
                if f.exists():
                    return f
        except OSError:
            return None
    return None


def _append(f, entry):
    with open(f, "a", encoding="utf-8") as fh:  # one short line per write: appends do not interleave
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")


def cmd_start(args):
    existing = find_log(args.dir or ".", down=False)
    if existing:
        print(f"search log already on: {existing} (one log per deck: start it in the folder the session works in)")
        return
    base = pathlib.Path(args.dir or ".").resolve()
    if base.name.lower() in ("output", "out", "build", "dist"):
        base = base.parent  # the session works in the folder above its output folder; the hook looks upward from there
    d = base / DIRNAME
    d.mkdir(parents=True, exist_ok=True)
    (d / FILENAME).touch()
    (d / ".gitignore").write_text("*\n")
    print(f"search log on: {d / FILENAME}")
    print("Claude Code logs every WebSearch and WebFetch from here on; elsewhere run `searchlog.py add` after each search.")


def cmd_hook(_args):
    """Never fails the tool call: any problem is swallowed and the hook exits 0."""
    try:
        data = json.load(sys.stdin)
        name = data.get("tool_name") or ""
        if name not in ("WebSearch", "WebFetch"):
            return
        f = find_log(data.get("cwd") or ".", down=False)  # upward only: never log into a deck folder below an unrelated session
        if not f:
            return
        ti = data.get("tool_input") or {}
        entry = {"at": _now(), "tool": "search" if name == "WebSearch" else "fetch"}
        if name == "WebSearch":
            entry["query"] = str(ti.get("query") or "")
            urls = re.findall(r"https?://[^\s\"'<>\\)\]]+", json.dumps(data.get("tool_response") or "", ensure_ascii=False))
            seen = []
            for u in urls:
                if u not in seen:
                    seen.append(u)
            if seen:
                entry["results"] = seen[:10]
        else:
            entry["url"] = str(ti.get("url") or "")
            if ti.get("prompt"):
                entry["note"] = "asked of the page: " + str(ti["prompt"])[:200]
        entry["session"] = str(data.get("session_id") or "")
        entry["tool_use_id"] = str(data.get("tool_use_id") or "")
        entry["by"] = str(data.get("agent_type") or ("subagent" if data.get("agent_id") else "session"))
        _append(f, entry)
    except Exception:  # noqa: BLE001 - a logging hook must never break the search it logs
        return


def cmd_add(args):
    f = find_log(args.dir or ".")
    if not f:
        sys.exit("no search log here: run `searchlog.py start` in the deck's folder first")
    entry = {"at": _now(), "tool": args.tool, "by": args.by or "manual"}
    if args.query:
        entry["query"] = args.query
    if args.url:
        entry["url"] = args.url
    if args.note:
        entry["note"] = args.note
    _append(f, entry)
    print(f"logged to {f}")


def _key(e):
    return e.get("tool_use_id") or "|".join(str(e.get(k) or "") for k in ("at", "tool", "query", "url"))


def cmd_import(args):
    spec_path = pathlib.Path(args.spec)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    f = pathlib.Path(args.log) if args.log else find_log(spec_path.parent) or find_log(".")
    if not f or not f.exists():
        sys.exit("no search log found next to the spec or in the current folder; pass --log FILE")
    research = spec.setdefault("research", {})
    log = research.setdefault("log", [])
    have = {_key(e) for e in log}
    n = max([int(m.group(1)) for e in log for m in [re.fullmatch(r"q(\d+)", e["id"])] if m] or [0])
    added = 0
    for line in f.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if _key(e) in have:
            continue
        n += 1
        clean = {"id": f"q{n}"}
        clean.update({k: e[k] for k in KEEP if e.get(k) not in (None, "", [])})
        if clean.get("tool") not in ("search", "fetch", "api", "other"):
            clean["tool"] = "other"
        log.append(clean)
        have.add(_key(e))
        added += 1
    searches = sum(1 for e in log if e["tool"] == "search")
    print(f"{added} new entr{'y' if added == 1 else 'ies'} from {f}; research.log now holds {len(log)} ({searches} searches)")
    if research.get("unlogged_reason") and log:
        print("note: research.unlogged_reason is still set; remove it now that the searches are logged")
    if added:
        print("next: tag each search with frame_id and unit (frames), purpose, and the data_points its results supplied")
    if args.write and added:
        spec_path.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {spec_path}")
    elif added:
        print("dry run: add --write to save")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("start"); s.add_argument("dir", nargs="?")
    sub.add_parser("hook")
    a = sub.add_parser("add")
    a.add_argument("--query"); a.add_argument("--url"); a.add_argument("--note"); a.add_argument("--by"); a.add_argument("--dir")
    a.add_argument("--tool", default="search", choices=["search", "fetch", "api", "other"])
    i = sub.add_parser("import"); i.add_argument("spec"); i.add_argument("--log"); i.add_argument("--write", action="store_true")
    args = ap.parse_args(argv)
    {"start": cmd_start, "hook": cmd_hook, "add": cmd_add, "import": cmd_import}[args.cmd](args)


if __name__ == "__main__":
    main()
