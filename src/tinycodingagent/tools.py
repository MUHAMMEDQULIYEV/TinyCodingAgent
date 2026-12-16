"""
tools.py: the things the agent can DO (not just say).

KEY IDEA: the model never runs code. It only *asks* for a tool by name,
with arguments, inside its reply:

    reply["tool_calls"] = [
        {"function": {"name": "read_file", "arguments": {"path": "README.md"}}}
    ]

Our code runs the real Python function, then sends the result back as a
message with role "tool". The model reads that and continues.

Each tool has 3 parts:
  1. a Python function that does the work
  2. a schema (a dict) that describes it to the model
  3. an entry in run_tool() that maps the name to the function
"""

import os


# ---------------------------------------------------------------------------
# 1. The functions
# ---------------------------------------------------------------------------
# Rule: a tool ALWAYS returns a string, even when something goes wrong.
# If the file doesn't exist, return "Error: ..." instead of crashing.
# The model can read the error and try again; a crash ends the agent.


def list_files(path: str = ".") -> str:
    """Return the names of the files and folders in `path`, one per line."""
    try:
        # listdir gives bare names only; sorted keeps the output stable
        names = sorted(os.listdir(path))
        SKIP = {".gitignore", ".git", "__pycache__", ".venv", "node_modules"}
        listnames = []
        for name in names:
            if name in SKIP:
                continue

            # isdir needs the full path, or it looks in the wrong folder
            full = os.path.join(path, name)  # "src" + "tinycodingagent" → "src/tinycodingagent"

            # the model only sees text, so a trailing "/" is how it knows
            # this is a folder (use list_files) and not a file (use read_file)
            if os.path.isdir(full):
                listnames.append(name + "/")
            else:
                listnames.append(name)

        return "\n".join(listnames)
    except Exception as e:
        # always return a string: the model can read the error and retry
        return f"Error: {e}"


def read_file(path: str) -> str:
    """Return the text content of the file at `path`."""
    # TODO 6: open the file and return its text
    #   hint: with open(path, encoding="utf-8") as f: ...
    # TODO 7: return an "Error: ..." string if the file is missing or
    #   is a folder (FileNotFoundError, IsADirectoryError)
    # Bonus: very long files fill the model's context. Cut them off,
    #   e.g. keep the first 20_000 characters and add "...(truncated)".
    pass


# ---------------------------------------------------------------------------
# 2. The schemas: what the model sees
# ---------------------------------------------------------------------------
# The model only knows a tool through this description. A clear
# "description" is what makes it pick the right tool.

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List the files and folders in a directory.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Directory to list. Defaults to '.'",
                    },
                },
                "required": [],
            },
        },
    },
    # TODO 8: write the schema for read_file, copying the shape above.
    #   It has one parameter, "path", and that one IS required.
]


# ---------------------------------------------------------------------------
# 3. Dispatch: tool name -> real function
# ---------------------------------------------------------------------------


def run_tool(name: str, arguments: dict) -> str:
    """Run the tool the model asked for and return its result as a string."""
    # TODO 9: if name is "list_files", call list_files(**arguments)
    #   (** unpacks the dict: {"path": "src"} becomes path="src")
    # TODO 10: same for "read_file"
    # TODO 11: for any other name, return f"Error: unknown tool {name}"
    #   (models sometimes invent tool names, so don't crash)
    # Bonus: a dict like {"list_files": list_files, ...} replaces the ifs.
    pass


# ---------------------------------------------------------------------------
# Quick manual test, no LLM needed:
#     uv run python -m tinycodingagent.tools
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print(run_tool("list_files", {"path": "."}))
    print("---")
    print(run_tool("read_file", {"path": "pyproject.toml"})[:200])
    print("---")
    print(run_tool("read_file", {"path": "no_such_file.txt"}))
    print(run_tool("fly_to_moon", {}))
