# Claude Code adapter

Copy the entire folder to `.claude/skills/design-judgment/` in the project (or `~/.claude/skills/design-judgment/` for personal scope). Do not copy only SKILL.md. The optional `djf.py install --destination ...` refuses overwrite. Invoke `/design-judgment` or ask for a substantive design decision. Current layout/invocation are described in [Claude Code skills](https://code.claude.com/docs/en/skills), checked 2026-11-29.

Resolve package root from the loaded skill path; use available shell/Python and research tools. Write all project artifacts outside the installed skill. Verify a supplied approved policy before execution. Record tool usage and invoke iteration checkpoints. Do not interpret autonomous design mode as tool preauthorization or external publication approval. Never set broad tool allowlists or modify host permissions as part of installation.

Start with the v1.4 assessment demo in README.md to verify the reasoning/policy path, then use real approved inputs. The demo receipt is deliberately rejected in ordinary runs. `djf.py demo` remains an optional legacy renderer check. Inspect rendered outputs with available tooling only when the task needs them. If a capability is missing, report the boundary and follow the shared adapter fallback.

## v1.4 default

Evaluate the decision before the interface. Follow root SKILL.md and use `djf.py assess` for exploration/decision/delivery checks when execution is available. Select an environment for the jobs; no document shell or canvas is predetermined. The old demo/run_project commands are compatibility examples, not proof that v1.4 reasoning gates passed. When independent evaluation or rendering cannot run, retain that pending status explicitly.
