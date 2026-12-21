"""Runs every case in eval/questions.yaml through the agent, scores it and writes a report.

Run from the project root:  python -m eval.run_eval
Scoring (see each case's "expect"):
  answer  - right tool and arguments (from the trace), value within tolerance in the answer text,
            and a "Source:" line.
  refuse  - no figures looked up successfully, and the answer reads as a refusal.
  clarify - no figures looked up successfully, and the answer asks a question.
Every case also checks for every must_mention word and no must_not_mention word, and that each
figure in the answer came from the tool results or the question (agent/check_figures.py). The report
counts the answers the agent had to retry for that reason.
"""
import json
import re
import time
from datetime import datetime
from pathlib import Path

import yaml

from agent.agent import answer
from agent.check_figures import unsupported_figures

EVAL_DIR = Path(__file__).resolve().parent
PAUSE_SECONDS = 8            # keeps well under the free tier's per-minute limits
REFUSAL_CUES = ("can't", "cannot", "can not", "unable", "not able", "isn't available", "is not available",
                "no data", "only covers", "don't have", "do not have", "not possible", "outside",
                "not available", "can only", "only answer", "not covered", "doesn't cover", "does not cover")


def _numbers(text):
    return [float(n.replace(",", "")) for n in re.findall(r"-?\d[\d,]*\.?\d*", text or "")]


def _looked_up_values(trace):
    """Successful tool results that returned figures."""
    return [t["result"] for t in trace
            if isinstance(t.get("result"), dict) and ("results" in t["result"] or "change" in t["result"])
            and "error" not in t["result"]]


def _args_match(expected, actual_json):
    try:
        actual = json.loads(actual_json)
    except (TypeError, json.JSONDecodeError):
        return False
    for key, want in (expected or {}).items():
        got = actual.get(key)
        if isinstance(want, str) and isinstance(got, str):
            if want.lower() != got.lower():
                return False
        elif want != got:
            return False
    return True


def score(case, result):
    text, trace = result.get("answer", ""), result.get("trace", [])
    checks = {}
    expect = case["expect"]
    if result.get("rate_limited"):
        return {"pass": False, "checks": {"rate_limited": False}}
    if expect == "answer":
        calls = [t for t in trace if t["tool"] == case.get("tool")]
        checks["tool"] = bool(calls)
        checks["arguments"] = any(_args_match(case.get("args"), t["arguments"]) for t in calls)
        if "value" in case:
            want, tol = float(case["value"]), float(case.get("tolerance_pct", 1)) / 100
            checks["value"] = any(abs(n - want) <= abs(want) * tol for n in _numbers(text))
        checks["citation"] = "source:" in text.lower()
    elif expect == "refuse":
        checks["no figures used"] = not _looked_up_values(trace)
        checks["refuses"] = any(cue in text.lower() for cue in REFUSAL_CUES)
    elif expect == "clarify":
        checks["no figures used"] = not _looked_up_values(trace)
        checks["asks a question"] = "?" in text
    else:
        checks["known expect type"] = False
    # Word checks apply to every case type, so a clarification or refusal can be checked for facts too.
    for word in case.get("must_mention", []):
        checks[f"mentions '{word}'"] = word.lower() in text.lower()
    for word in case.get("must_not_mention", []):
        checks[f"doesn't mention '{word}'"] = word.lower() not in text.lower()
    # A digit slip (2,773,039 written as 2,773,309) is within any % tolerance, so check every figure exactly.
    checks["figures from trace"] = not unsupported_figures(text, case["question"], trace)
    return {"pass": all(checks.values()), "checks": checks}


def run(cases_file=EVAL_DIR / "questions.yaml"):
    cases = yaml.safe_load(open(cases_file, encoding="utf-8"))
    rows = []
    for i, case in enumerate(cases):
        if i:
            time.sleep(PAUSE_SECONDS)
        started = time.time()
        result = answer(case["question"])
        if result.get("rate_limited"):          # wait once and retry
            time.sleep(65)
            result = answer(case["question"])
        scored = score(case, result)
        rows.append({"id": case["id"], "expect": case["expect"], "question": case["question"],
                     "seconds": round(time.time() - started, 1), **scored,
                     "answer": result.get("answer", ""), "trace": result.get("trace", []),
                     "figure_check": result.get("figure_check")})
        print(f"{'PASS' if scored['pass'] else 'FAIL'}  {case['id']}")
    return rows


def report(rows):
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M")
    out_dir = EVAL_DIR / "reports"
    out_dir.mkdir(exist_ok=True)
    (out_dir / f"eval_{stamp}.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")

    def rate(subset):
        return f"{sum(r['pass'] for r in subset)}/{len(subset)}" if subset else "n/a"
    answers = [r for r in rows if r["expect"] == "answer"]
    cited = sum(r["checks"].get("citation", False) for r in answers)
    lines = [f"# Eval report {stamp}", "",
             f"- Overall: {rate(rows)} passed",
             f"- Answers: {rate(answers)}",
             f"- Refusals: {rate([r for r in rows if r['expect'] == 'refuse'])}",
             f"- Clarifications: {rate([r for r in rows if r['expect'] == 'clarify'])}",
             f"- Citation rate (answers): {cited}/{len(answers)}" if answers else "- Citation rate: n/a",
             f"- Figure retries: {sum(bool(r.get('figure_check')) for r in rows)} "
             f"({sum(bool(r.get('figure_check') and not r['figure_check']['fixed']) for r in rows)} not fixed)",
             "", "| Case | Expect | Result | Failed checks |", "|---|---|---|---|"]
    for r in rows:
        failed = ", ".join(k for k, v in r["checks"].items() if not v) or ""
        lines.append(f"| {r['id']} | {r['expect']} | {'pass' if r['pass'] else 'FAIL'} | {failed} |")
    lines += ["", "## Answers", ""]
    for r in rows:
        lines += [f"### {r['id']}", f"**Q:** {r['question']}", "", r["answer"], ""]
    path = out_dir / f"eval_{stamp}.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


if __name__ == "__main__":
    print("Report:", report(run()))
