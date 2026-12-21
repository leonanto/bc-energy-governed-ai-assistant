"""Governed AI Analytics Assistant: one-page Streamlit app.

Run from the project root:  streamlit run app/app.py
"""
import json
import os
import sys
from datetime import date
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

# On Streamlit Community Cloud the keys live in Streamlit secrets; locally they come from .env.
try:
    for key, value in st.secrets.items():
        if isinstance(value, str):
            os.environ.setdefault(key, value)
except Exception:
    pass

from agent.agent import answer  # noqa: E402  (after the secrets are in the environment)

HISTORY_TURNS = 3  # earlier question-and-answer pairs sent with each question, for follow-ups
MAX_QUESTIONS_PER_DAY = int(os.getenv("MAX_QUESTIONS_PER_DAY", "100"))  # about 250 model requests
EXAMPLES = [
    "What was Vancouver's electricity use in 2022?",
    "Capital region home gas, 2015 vs 2022",
    "What was Port Alberni's electricity use in 2020?",
    "What will Surrey's electricity use be in 2030?",
]


@st.cache_resource
def daily_counter():
    """Shared by every visitor to this app instance; resets each day."""
    return {"day": date.today(), "count": 0}


def take_question():
    counter = daily_counter()
    if counter["day"] != date.today():
        counter.update(day=date.today(), count=0)
    if counter["count"] >= MAX_QUESTIONS_PER_DAY:
        return False
    counter["count"] += 1
    return True


def show_trace(question, answer_text, trace):
    """Steps tab in the original layout; Raw trace tab with question, answer and tool calls to copy."""
    if not trace:
        st.caption("No data was looked up for this answer.")
        return
    steps = []
    for step in trace:
        try:
            arguments = json.loads(step["arguments"])
        except (TypeError, json.JSONDecodeError):
            arguments = step["arguments"]
        steps.append({"tool": step["tool"], "arguments": arguments, "result": step["result"]})
    steps_tab, raw_tab = st.tabs(["Steps", "Raw trace"])
    with steps_tab:
        for i, step in enumerate(steps, start=1):
            st.markdown(f"**{i}. Tool:** `{step['tool']}`")
            st.json(step["arguments"], expanded=False)
            st.markdown("Result")
            st.json(step["result"], expanded=False)
    with raw_tab:
        st.caption("Hover over the tree and use the copy icon to copy everything.")
        st.json({"question": question, "answer": answer_text, "tool_calls": steps}, expanded=False)


st.set_page_config(page_title="Governed AI Analytics Assistant", page_icon="⚡", layout="centered")
st.title("Governed AI Analytics Assistant")
st.caption("Answers questions about BC building energy and emissions from governed metrics "
           "(CEEI Buildings Data 2007–2022), with a source for every figure.")

with st.sidebar:
    st.header("What it can answer")
    st.markdown("- Electricity, natural gas, piped propane and RNG consumption\n"
                "- Building emissions (tCO2e)\n- Consumption per connection\n"
                "- Change between two years\n"
                "- For a BC community, regional district or all of BC, 2007–2022")
    st.header("What it won't answer")
    st.markdown("- Forecasts or years after 2022\n- Per-capita or household figures\n"
                "- Totals that add different energy types\n- Places outside BC")
    st.caption("CEEI has no data for 2008, 2009 or 2011. Figures come from utility reports; "
               "the estimated fuels (wood, heating oil, delivered propane) aren't included.")

if "history" not in st.session_state:
    st.session_state.history = []

st.markdown("**Try an example:**")
cols = st.columns(2)
clicked = None
for i, example in enumerate(EXAMPLES):
    if cols[i % 2].button(example, use_container_width=True):
        clicked = example

def chat_history(earlier_items):
    """The last HISTORY_TURNS answered turns as user/assistant messages, text only. Turns that hit the
    question or rate limit, or failed, are left out: they carry no context worth following up on."""
    usable = [i for i in earlier_items
              if i.get("answer") and not i.get("warning") and not i.get("error")]
    messages = []
    for i in usable[-HISTORY_TURNS:]:
        messages += [{"role": "user", "content": i["question"]},
                     {"role": "assistant", "content": i["answer"]}]
    return messages


def answer_item(item, earlier_items):
    """Fills in item's answer. Counted once, so an answer cut short by a new message isn't counted twice."""
    if not item.get("counted"):
        if not take_question():
            item.update(answer="Today's question limit for this demo has been reached. Please try again tomorrow.",
                        warning=True)
            return
        item["counted"] = True
    with st.spinner("Looking up governed metrics…"):
        try:
            result = answer(item["question"], history=chat_history(earlier_items))
        except Exception as exc:  # keep the page up; show the reason
            result = {"answer": "Something went wrong while answering. Please try again.",
                      "trace": [], "error": str(exc)}
    item.update(answer=result["answer"], trace=result.get("trace", []),
                warning=bool(result.get("rate_limited")), error=result.get("error"))


# A new message reruns the script and stops any answer in progress. Saving each question before
# answering it, and answering every unanswered one in order, means an interrupted question is
# answered on the next run instead of disappearing.
question = st.chat_input("Ask about BC building energy or emissions") or clicked
if question:
    st.session_state.history.append({"question": question, "answer": None, "trace": []})

for n, item in enumerate(st.session_state.history):
    with st.chat_message("user"):
        st.markdown(item["question"])
    with st.chat_message("assistant"):
        if item["answer"] is None:
            answer_item(item, st.session_state.history[:n])
        if item.get("warning"):
            st.warning(item["answer"])
            if not item.get("counted"):
                continue  # question limit reached: nothing was looked up
        else:
            st.markdown(item["answer"])
        if item.get("error"):
            st.caption(f"Error: {item['error'][:300]}")
        with st.expander("How this was answered"):
            show_trace(item["question"], item["answer"], item["trace"])
