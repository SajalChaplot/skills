# Codex adapter

Copy the complete folder to `.agents/skills/design-judgment/` in the project, or your configured user skill location. Invoke `$design-judgment` or describe the relevant design work. Do not install the nested legacy directories alone. See the [current skill documentation](https://learn.chatgpt.com/docs/build-skills), checked 2026-11-29.

Locate this package from SKILL.md, inspect the brief and actual source artifacts, and use available browsing, extraction and Python tools. Write project work to a user-chosen folder outside the installed skill. Surface a concrete policy proposal before requesting human approval. A prior instruction to design autonomously does not approve organization policy; a valid existing policy receipt avoids asking again.

Run the approved-policy validator, author alternatives, use the v1.4 assessment path for thinking/policy checks before selecting a presentation; run_project.py remains the optional legacy initial build. Inspect actual rendered output when presentation is part of the task. Record tool/time checkpoints and use the feedback controller before dependent rework. Respect the host's permission model independently of policy scores. Never infer publication approval from may_continue.

`agents/openai.yaml` supplies discoverable metadata with automatic selection allowed. If installation does not appear, check the folder scope and restart/reload the host as needed. Adapter packaging is tested locally; live installation in the user's Codex configuration is intentionally left for their chosen project.

## v1.4 default

Evaluate the decision before the interface. Follow root SKILL.md and use `djf.py assess` for exploration/decision/delivery checks when execution is available. Select an environment for the jobs; no document shell or canvas is predetermined. The old demo/run_project commands are compatibility examples, not proof that v1.4 reasoning gates passed. When independent evaluation or rendering cannot run, retain that pending status explicitly.
