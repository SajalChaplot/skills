# Host adapters

Use the adapter for your current host, then return to the root skill. The package is self-contained and uses no host-specific hard-coded user paths.

- [Claude.ai](claude-ai.md): ZIP upload, ephemeral file handling and capabilities.
- [Claude Code](claude-code.md): folder installation and local execution.
- [Codex](codex.md): project skill installation and local execution.

At session start identify: filesystem/Python execution, browsing/research, document extraction, HTML viewing and artifact download. Missing capabilities must remain visible. No execution means manual/instruction-only mode; show required commands and mark deterministic checks unrun. Missing research means hypotheses or blocked sourcing, not fabricated research. Adapters never relax organization approval, budgets or action authorization.

For v1.4, distinguish reasoning evaluation (no interface required) from delivery evaluation (rendered artifact evidence). Helpers do not supply a live judge. Use a fresh host agent or human reviewer when available; never invent independence or silently convert missing capabilities into a pass.
