"""
llm.py: the only file that talks to the language model.

Keeping all LLM code in one place means that if you later switch from
Ollama to another provider, this is the only file you have to change.
The rest of the agent just calls `chat(messages, tools)`.
"""

import os

import ollama

# Which model to use. Read from an environment variable so you can switch
# models without editing code:   OLLAMA_MODEL=llama3.1 uv run tinycodingagent
# Pick a model that supports tool calling (needed from Stage 2 on).
MODEL = os.environ.get("OLLAMA_MODEL", "qwen3:8b")


def chat(messages: list[dict], tools: list | None = None) -> dict:
    """
    Send the whole conversation to the model and return its reply.

    `messages` is a list of dicts, each with a "role" and "content":
        {"role": "system",    "content": "You are a coding agent..."}
        {"role": "user",      "content": "What files are here?"}
        {"role": "assistant", "content": "Let me check..."}

    KEY IDEA: the model has no memory. It only "remembers" the conversation
    because we send the full history every time. If you drop a message from
    the list, the model has never seen it.

    `tools` is for Stage 2. Leave it as None for now.

    Returns the assistant's message as a plain dict, ready to append to
    `messages`, which is how it becomes part of the history.
    """
    response = ollama.chat(
        model=MODEL,
        messages=messages,
        tools=tools,
    )

    # `response.message` is a pydantic object with .role, .content and
    # .tool_calls (tool_calls stays empty until we give the model tools).
    # model_dump() turns it into a plain dict, and exclude_none drops empty fields.
    return response.message.model_dump(exclude_none=True)


# ---------------------------------------------------------------------------
# Quick manual test: run this file directly to check Ollama works.
#     uv run python -m tinycodingagent.llm
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    history = [
        {"role": "system", "content": "You are a helpful assistant. Be brief."},
        {"role": "user", "content": "My name is Alex. Say hi."},
    ]
    reply = chat(history)
    print("1st reply:", reply["content"])

    # Append the reply, then ask something that needs the earlier messages.
    # This shows the history idea from chat()'s docstring in action.
    history.append(reply)
    history.append({"role": "user", "content": "What is my name?"})
    print("2nd reply:", chat(history)["content"])
