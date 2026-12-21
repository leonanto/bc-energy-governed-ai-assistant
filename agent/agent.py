"""The agent loop: question -> model -> tool calls -> results -> cited answer.

Run from the project root:
    python -m agent.agent "What was Vancouver's electricity use in 2022?"
    python -m agent.agent --trace "..."     (also prints the tool calls and results)
"""
import json
import sys

from agent.ask_model import ModelRateLimited, ask_model
from agent.check_figures import unsupported_figures
from agent.prompts import SYSTEM_PROMPT
from agent.run_tools import run_tool
from agent.tools import TOOLS

MAX_TOOL_ROUNDS = 5   # a question about every fuel can need 4 lookups
RATE_LIMIT_MESSAGE = ("The assistant has reached its free model limit. Please try again in a minute, "
                      "or tomorrow if the daily limit is used up.")
FIGURE_MISMATCH_MESSAGE = ("I couldn't write this answer reliably: a figure in it didn't match the governed data. "
                           "Open 'How this was answered' to see what was looked up, or ask again.")


def _show(number):
    return f"{int(number):,}" if number == int(number) else f"{number:,}"


def _checked(question, text, messages, trace):
    """Every figure in the answer must come from a tool result or the question (agent/check_figures.py).
    If one doesn't, ask once for a corrected answer; if that still fails, say so instead of showing it."""
    wrong = unsupported_figures(text, question, trace)
    if not wrong:
        return {"answer": text, "trace": trace}
    retry_messages = messages + [
        {"role": "assistant", "content": text},
        {"role": "user", "content": (f"These figures in your answer aren't in the tool results: "
                                     f"{', '.join(_show(n) for n in wrong)}. Rewrite the answer, copying "
                                     f"every figure exactly as the tool returned it.")},
    ]
    reply = ask_model(retry_messages, tools=TOOLS, tool_choice="none")
    retry = (reply.content or "").strip()
    still_wrong = unsupported_figures(retry, question, trace) if retry and not reply.tool_calls else wrong
    check = {"unsupported": wrong, "retried": True, "fixed": not still_wrong}
    if not still_wrong:
        return {"answer": retry, "trace": trace, "figure_check": check}
    return {"answer": FIGURE_MISMATCH_MESSAGE, "trace": trace, "figure_check": dict(check, still_unsupported=still_wrong)}


def answer(question, history=None):
    """Returns {"answer": text, "trace": [tool calls and results]}.

    history: earlier turns as [{"role": "user"|"assistant", "content": text}, ...], oldest first.
    Only their text is sent, never their tool calls or results: earlier figures can then only help
    the model work out what a follow-up refers to, and _checked() still accepts only figures looked
    up in this turn, so an old figure repeated without a new lookup is caught."""
    messages = [{"role": "system", "content": SYSTEM_PROMPT},
                *(history or []),
                {"role": "user", "content": question}]
    trace = []
    try:
        for _ in range(MAX_TOOL_ROUNDS):
            reply = ask_model(messages, tools=TOOLS)
            if not reply.tool_calls:
                if (reply.content or "").strip():
                    return _checked(question, reply.content, messages, trace)
                break  # an empty reply: ask once more for the answer below
            # Send the model's message back exactly as received: Gemini attaches a thought signature
            # to its tool calls, and a rebuilt message without it is rejected with a 400.
            messages.append(reply.model_dump(exclude_none=True))
            for call in reply.tool_calls:
                result = run_tool(call.function.name, call.function.arguments)
                trace.append({"tool": call.function.name, "arguments": call.function.arguments, "result": result})
                messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
        # Tool-call limit reached, or an empty reply: ask once for the answer from the results so far.
        messages.append({"role": "user", "content": "Answer the question now, using only the tool results above."})
        # Tools stay declared (the history holds tool calls) but "none" forbids a new one:
        # without it Gemini asked for yet another lookup here and the answer came back empty.
        reply = ask_model(messages, tools=TOOLS, tool_choice="none")
        text = (reply.content or "").strip()
        if not text or reply.tool_calls:
            text = ("I looked up the figures but couldn't write the answer. "
                    "Open 'How this was answered' to see them, or try a narrower question.")
            return {"answer": text, "trace": trace}
        return _checked(question, text, messages, trace)
    except ModelRateLimited:
        return {"answer": RATE_LIMIT_MESSAGE, "trace": trace, "rate_limited": True}


if __name__ == "__main__":
    show_trace = "--trace" in sys.argv
    question = " ".join(a for a in sys.argv[1:] if a != "--trace") or "What was Vancouver's electricity use in 2022?"
    result = answer(question)
    print(result["answer"])
    if show_trace:
        print(json.dumps(result["trace"], indent=2))
