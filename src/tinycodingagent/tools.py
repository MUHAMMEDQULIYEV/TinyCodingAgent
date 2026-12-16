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
    try:
        # default mode "r" = read only; the file is never changed
        with open(path, encoding="utf-8") as f:
            return f.read()
    # specific errors first, Exception last (it matches everything).
    # each message tells the model what to try next.
    except FileNotFoundError:
        return f"Error: file not found: {path}. Use list_files to check the path."
    except IsADirectoryError:
        return f"Error: {path} is a folder. Use list_files instead."
    except Exception as e:
        # anything else, e.g. UnicodeDecodeError for images/binary files
        return f"Error: {e}"

    # Bonus (not done yet): very long files fill the model's context. Cut them off,
    #   e.g. keep the first 20_000 characters and add "...(truncated)".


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
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "open path and read it",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "path for reading",
                    },
                },
                "required": ["path"],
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
    # ** unpacks the dict: {"path": "src"} becomes path="src"
    try:
        if name == "list_files":
            return list_files(**arguments)
        elif name == "read_file":
            return read_file(**arguments)
        else:
            # models sometimes invent tool names, so don't crash
            return f"Error: unknown tool {name}"
    except Exception as e:
        # wrong arguments (missing "path", typo like "pth") fail while
        # Python is *calling* the function, before the tool's own try runs,
        # so they must be caught here
        return f"Error: {e}"
    # Bonus (later): a dict like {"list_files": list_files, ...} replaces the ifs.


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
