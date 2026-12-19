"""Checks that every figure in an answer came from the tool results (or the question).

The model copies figures from tool results into its answer, and a small model can slip a digit
(2,773,039 written as 2,773,309). Nothing else would notice: the answer still carries a source line.
agent.answer() uses this to retry or refuse, and the eval reports it on every case.

    unsupported_figures(answer_text, question, trace) -> sorted list of numbers with no source
"""
import re

FIRST_YEAR, LAST_YEAR = 2007, 2022
NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")


def _norm(text_number):
    return round(float(text_number.replace(",", "")), 1)


def _numbers_in_text(text):
    found = set()
    for match in NUMBER.findall(text or ""):
        try:
            found.add(_norm(match.rstrip(",")))
        except ValueError:
            pass
    return found


def _collect(obj, out):
    """Every number a tool result holds: numeric fields, and numbers written inside text such as a caveat reason."""
    if isinstance(obj, dict):
        for value in obj.values():
            _collect(value, out)
    elif isinstance(obj, list):
        for value in obj:
            _collect(value, out)
    elif isinstance(obj, bool):
        pass
    elif isinstance(obj, (int, float)):
        out.add(round(float(obj), 1))
    elif isinstance(obj, str):
        out |= _numbers_in_text(obj)
    return out


def allowed_figures(question, trace):
    allowed = set(range(FIRST_YEAR, LAST_YEAR + 1))
    allowed = {float(y) for y in allowed} | _numbers_in_text(question)
    for step in trace or []:
        _collect(step.get("result"), allowed)
    return allowed


def unsupported_figures(answer_text, question, trace):
    """Numbers in the answer (above its source line) that no tool result or the question contains.
    Whole numbers under 10 are ignored: counts such as "1 of 2 figures" and list markers."""
    body = re.split(r"(?i)\bsource:", answer_text or "")[0]  # the source line may share the last line
    allowed = allowed_figures(question, trace)
    return sorted(n for n in _numbers_in_text(body)
                  if n not in allowed and not (n < 10 and n == int(n)))
