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

## How it works
1. Your message and the tool list go to the model.
2. If the model asks for a tool, the agent runs it and sends back the result.
3. This repeats until the model answers in plain text.

## Status
- [x] Stage 1: chat loop
- [x] Stage 2: `list_files`, `read_file`
- [ ] Stage 3: None