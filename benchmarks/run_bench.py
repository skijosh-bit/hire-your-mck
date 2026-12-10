"""Run the side-by-side validation described in PROTOCOL.md.

Usage:
  python run_bench.py order                      fix the seeded run order (runs/order.json); once, before the first run
  python run_bench.py one Q ARM N [--attempt K]  one run, e.g. `one q1 C 1`
  python run_bench.py all [--from T]             every triplet in runs/order.json, three arms at a time
  python run_bench.py smoke ARM                  a 2-minute check that the arm loads (not part of the results)

Each run gets runs/<q>-<arm>-<n>-a<k>/ with work/ (the run's folder), prompt.txt, transcript.jsonl (stream-json),
stderr.txt and meta.json (flags, commits, start, end, exit, timeout). Standard library only.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import random
import subprocess
import sys
import threading

HERE = pathlib.Path(__file__).resolve().parent
RUNS = HERE / "runs"
VENV_BIN = HERE / ".venv" / "bin"
ARMS = {"A": None, "B": HERE / ".arms" / "upstream" / "plugin", "C": HERE / ".arms" / "fork" / "plugin"}
MODEL = "claude-opus-5-5"
TOOLS = "Bash,Read,Write,Edit,Glob,Grep,WebSearch,WebFetch,Agent,Task,TodoWrite,Skill"
LIMIT_S = 3600
ISOLATION = ["--setting-sources", "project,local"]  # user plugins, skills and settings off; --plugin-dir still loads (smoke test)

OPENING = (
    "Build me a consulting-style PowerPoint deck, about 10 slides, that answers the question below for our CEO, with a "
    "source for every number. Save the deck and any supporting files in ./output/.\n\n"
    "You are running unattended: nobody will answer questions. Wherever you would ask me something, use my answers below; "
    "for anything they do not cover, pick the option you would recommend, carry on, and list those choices at the end. "
    "Do not stop until the files are written.\n\n")
COMMON = ("- What to build: a full deck with data, about 10 slides. Audience: the CEO, who will decide. Material: none; "
          "research the web. Look: your default.\n")
TAIL = ("- Data we have: nothing internal that would help; public sources only. The storyline is approved as you draft it. "
        "For any missing number, use your recommended value with its basis.\n")
BRIEFS = {
    "q1": ("Context: we are a dental group opening three clinics in the Austin–Round Rock–San Marcos metro in 2027 and need to "
           "hire about 12 dental hygienists.\n\nMy answers:\n" + COMMON +
           "- Primary question: Should we pay hygienists in Austin at the local 90th percentile to hire fast, and what would "
           "that cost compared with paying the median?\n"
           "- Secondary questions: What do hygienists in the Austin metro earn at the median and the 90th percentile? How does "
           "that compare with the US? How tight is the hygienist labour market in Austin?\n"
           "- My hypothesis: hygienists are scarce in Austin, so we have to pay at the 90th percentile to hire.\n" + TAIL),
    "q2": ("Context: we run a home-care agency entering the Phoenix–Mesa–Chandler metro in 2027 with 40 caregivers (home health "
           "and personal care aides).\n\nMy answers:\n" + COMMON +
           "- Primary question: Should we pay our caregivers in Phoenix at the local median or at the 90th percentile, and what "
           "is the annual cost difference?\n"
           "- Secondary questions: What do aides in the Phoenix metro earn at the median and the 90th percentile? How does "
           "Phoenix compare with the US? How large is the aide workforce there?\n"
           "- My hypothesis: caregivers in Phoenix are paid well below the national median, so paying the local median is "
           "enough to compete.\n" + TAIL),
}


def prompt_for(q, arm):
    return ("Use the hire-your-mck skill.\n\n" if arm in ("B", "C") else "") + OPENING + BRIEFS[q]


def _now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()


def _commit(path):
    try:
        return subprocess.run(["git", "-C", str(HERE.parent), "rev-parse", "--short", path], capture_output=True, text=True).stdout.strip()
    except OSError:
        return None


def run_one(q, arm, n, attempt=1, prompt=None, limit=LIMIT_S, tag=None):
    name = tag or f"{q}-{arm}-{n}-a{attempt}"
    d = RUNS / name
    work = d / "work"
    work.mkdir(parents=True, exist_ok=False)
    (work / "output").mkdir()
    text = prompt or prompt_for(q, arm)
    (d / "prompt.txt").write_text(text, encoding="utf-8")
    if arm == "C":  # the fork's search log on, as a user of the fork would have it (not used for scoring)
        subprocess.run([str(VENV_BIN / "python"), "-I", str(ARMS["C"] / "skills/hire-your-mck/scripts/searchlog.py"), "start",
                        str(work)], capture_output=True)
    cmd = ["claude", "-p", "--model", MODEL, "--output-format", "stream-json", "--verbose", *ISOLATION,
           "--allowedTools", TOOLS, "--no-session-persistence"]
    if ARMS[arm]:
        cmd += ["--plugin-dir", str(ARMS[arm])]
    cmd += ["--", text]
    env = dict(os.environ, PATH=f"{VENV_BIN}:{os.environ.get('PATH', '')}")
    meta = {"run": name, "question": q, "arm": arm, "n": n, "attempt": attempt, "model": MODEL, "flags": cmd[1:-1],
            "plugin_commit": {"B": _commit("upstream/main"), "C": _commit("HEAD")}.get(arm), "started": _now()}
    timed_out = False
    with open(d / "transcript.jsonl", "w", encoding="utf-8") as out, open(d / "stderr.txt", "w", encoding="utf-8") as err:
        p = subprocess.Popen(cmd, cwd=work, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err, text=True)
        try:
            p.wait(timeout=limit)
        except subprocess.TimeoutExpired:
            timed_out = True
            p.kill()
            p.wait()
    meta.update(ended=_now(), exit=p.returncode, timed_out=timed_out,
                outputs=sorted(str(x.relative_to(work)) for x in work.rglob("*") if x.is_file() and ".hire-your-mck" not in x.parts))
    (d / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return meta


def cmd_order(_a):
    f = RUNS / "order.json"
    if f.exists():
        sys.exit(f"{f} exists; the order is fixed once")
    RUNS.mkdir(exist_ok=True)
    triplets = [{"q": q, "n": n} for q in ("q1", "q2") for n in (1, 2, 3)]
    random.Random(20261210).shuffle(triplets)
    sha = {n: hashlib.sha256((HERE / n).read_bytes()).hexdigest() for n in ("PROTOCOL.md", "ground-truth.json", "run_bench.py", "analyze.py")}
    f.write_text(json.dumps({"seed": 20261210, "fixed_at": _now(), "sha256": sha, "triplets": triplets}, indent=2))
    print(json.dumps(triplets))


def cmd_all(a):
    order = json.loads((RUNS / "order.json").read_text())["triplets"]
    for i, t in enumerate(order[a.start:a.to], start=a.start):
        print(f"[{_now()}] triplet {i}: {t['q']} run {t['n']}", flush=True)
        results = {}

        def go(arm, t=t):
            for attempt in (1, 2, 3):
                m = run_one(t["q"], arm, t["n"], attempt)
                infra = m["exit"] not in (0, None) and not m["outputs"] and not m["timed_out"]
                results[arm] = m
                if not infra:
                    break
        threads = [threading.Thread(target=go, args=(arm,)) for arm in "ABC"]
        for th in threads:
            th.start()
        for th in threads:
            th.join()
        for arm in "ABC":
            m = results[arm]
            print(f"   {arm}: exit {m['exit']} timeout {m['timed_out']} files {len(m['outputs'])} attempt {m['attempt']}", flush=True)


def cmd_smoke(a):
    text = ("Do exactly this, then stop: (1) list the skills you have available, by name; (2) run the WebSearch tool once "
            "with the query 'bls oews dental hygienists'; (3) use the Agent tool to start one general-purpose subagent whose "
            "only task is to run WebSearch once with the query 'bls oews home health aides'. Then reply DONE.")
    m = run_one("q1", a.arm, 0, prompt=text, limit=300, tag=f"smoke-{a.arm}-{datetime.datetime.now():%H%M%S}")
    print(json.dumps(m, indent=2))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("order")
    o = sub.add_parser("one"); o.add_argument("q"); o.add_argument("arm"); o.add_argument("n", type=int); o.add_argument("--attempt", type=int, default=1)
    al = sub.add_parser("all"); al.add_argument("--from", dest="start", type=int, default=0); al.add_argument("--to", type=int, default=None)
    s = sub.add_parser("smoke"); s.add_argument("arm")
    a = ap.parse_args()
    if a.cmd == "one":
        print(json.dumps(run_one(a.q, a.arm, a.n, a.attempt), indent=2))
    else:
        {"order": cmd_order, "all": cmd_all, "smoke": cmd_smoke}[a.cmd](a)


if __name__ == "__main__":
    main()
