# Claude.ai adapter

Upload the ZIP with `design-judgment/` as its root skill folder through Customize → Skills → Create skill → Upload a skill, then enable it. UI availability depends on account/admin settings. See the [official guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) (checked 2026-11-29).

Ask Claude to use design-judgment and read its root SKILL.md. Supply a real brief and documents, or request policy research. Determine whether code execution/file creation, browsing and document extraction are available. Do not assume access to local machine paths, persistent processes or an installed CLI.

With Python execution, locate the uploaded skill directory, execute helpers there and write project files to the session's working files. Use the human-approved policy gate; never create its receipt for the user. Produce download links to the decision/evaluation records and changed source artifacts; include review/prototype outputs when appropriate to the task. Use the chosen environment rather than a predetermined shell. Keep approved policy versions outside the ephemeral session and re-upload them when needed.

Without code execution, follow the decision protocol conversationally, output the structured proposal/records and state that automated validation/rendering were not run. Without browsing, keep research suggestions as hypotheses. Do not claim a clickable prototype has been tested merely because HTML text was generated.

To consume offline feedback, the human attaches exported JSON; version-match and triage it before controller use. No live callback or scheduled agent integration is bundled.

## v1.4 default

Evaluate the decision before the interface. Follow root SKILL.md and use `djf.py assess` for exploration/decision/delivery checks when execution is available. Select an environment for the jobs; no document shell or canvas is predetermined. The old demo/run_project commands are compatibility examples, not proof that v1.4 reasoning gates passed. When independent evaluation or rendering cannot run, retain that pending status explicitly.
