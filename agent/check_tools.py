"""Shows which tool and arguments the model picks for a question. Runs no tool code."""
import json
import sys

from agent.ask_model import ask_model
from agent.tools import TOOLS

question = " ".join(sys.argv[1:]) or "What was Vancouver's electricity use in 2022?"
reply = ask_model([{"role": "user", "content": question}], tools=TOOLS)

if reply.tool_calls:
    for call in reply.tool_calls:
        print("tool:", call.function.name)
        print(json.dumps(json.loads(call.function.arguments), indent=2))
else:
    print("no tool call, text reply:", reply.content)