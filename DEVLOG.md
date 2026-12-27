## 2026-12-27: Stage 2, tools

**Done:** the agent can list and read files.
**Learned:** the model never runs code. It asks for a tool, and my code runs it.
**Decision:** tools return errors as strings, so the model can retry instead of the agent crashing.
**Next:** truncate long files so they don't fill the context.