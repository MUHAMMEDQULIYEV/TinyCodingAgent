# TinyCodingAgent

A small coding agent built from scratch in Python to learn how agents work.
It runs on a local model through Ollama and can explore and read your files.

## Setup
Needs Python 3.12+, [uv](https://docs.astral.sh/uv/) and [Ollama](https://ollama.com).

```bash
ollama pull qwen3:8b
uv run tinycodingagent
```

Use another model that supports tool calling:
`OLLAMA_MODEL=llama3.1 uv run tinycodingagent`

## Example
```text
$ uv run tinycodingagent
Chat started. Type 'exit' to quit.

You > which files are here?

● list_files(.)
.
├── .agents/
├── .claude/
├── playground/
├── src/
├── .env
├── .python-version
├── DEVLOG.md
├── README.md
├── pyproject.toml
├── skills-lock.json
└── uv.lock

(answer shortened)

You > read pyproject.toml and tell me the dependencies

● read_file(pyproject.toml)
└── 20 lines

╭─ Agent ──────────────────────────────────────────────────────────────────────╮
│ The pyproject.toml file lists the following dependencies:                    │
│                                                                              │
│  • ollama>=0.6.5                                                             │
│  • rich>=15.0.0                                                              │
│                                                                              │
│ These are the required packages for the project. Let me know if you'd like   │
│ to explore other sections of the file!                                       │
╰──────────────────────────────────────────────────────────────────────────────╯

You > exit
Bye!
```

## How it works
1. Your message and the tool list go to the model.
2. If the model asks for a tool, the agent runs it and sends back the result.
3. This repeats until the model answers in plain text.

## Status
- [x] Stage 1: chat loop
- [x] Stage 2: `list_files`, `read_file`
- [ ] Stage 3: None