"""The only place the app calls a model provider (project rule: every model call goes through ask_model()).

The provider comes from LLM_PROVIDER in .env (see .env.example). Gemini and Groq both offer an
OpenAI-compatible chat API, so one client covers both and switching is a configuration change.

Smoke test, from the project root with the venv active:
    python -m agent.ask_model "Say hello in five words"
"""
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError

load_dotenv()

PROVIDERS = {
    "gemini": {
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "key_env": "GEMINI_API_KEY",
        "default_model": "gemini-3.5-flash-lite",
    },
    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "key_env": "GROQ_API_KEY",
        "default_model": "openai/gpt-oss-120b",
    },
}


class ModelRateLimited(Exception):
    """The provider's rate limit was hit. The app catches this and shows a friendly message."""


def _client_and_model():
    provider = os.getenv("LLM_PROVIDER", "gemini").strip().lower()
    if provider not in PROVIDERS:
        raise ValueError(f"LLM_PROVIDER must be one of {sorted(PROVIDERS)}, not {provider!r}")
    config = PROVIDERS[provider]
    key = os.getenv(config["key_env"])
    if not key:
        raise RuntimeError(f"{config['key_env']} isn't set. Copy .env.example to .env and add the key.")
    model = os.getenv("LLM_MODEL") or config["default_model"]
    return OpenAI(api_key=key, base_url=config["base_url"]), model


def ask_model(messages, tools=None, temperature=0.0, tool_choice="auto"):
    """Send one chat request and return the assistant message.

    messages: OpenAI-style list of {"role": ..., "content": ...} dicts.
    tools: OpenAI-style tool definitions, or None.
    tool_choice: "auto" lets the model call tools; "none" makes it answer in text. Sent only with tools.
    Returns the message object: .content holds text, .tool_calls holds any tool calls.
    Raises ModelRateLimited when the provider's limit is hit.
    """
    client, model = _client_and_model()
    request = {"model": model, "messages": messages, "temperature": temperature}
    if tools:
        request["tools"] = tools
        request["tool_choice"] = tool_choice
    try:
        response = client.chat.completions.create(**request)
    except RateLimitError as exc:
        raise ModelRateLimited(str(exc)) from exc
    return response.choices[0].message


if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:]) or "Say hello in five words."
    reply = ask_model([{"role": "user", "content": prompt}])
    print(reply.content)
