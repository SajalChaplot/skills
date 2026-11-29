# Bounded iterative controller

The fixed dependency graph is journeys → IA → concepts → prototype → validation. Preserve the original v1.2.1 feedback controller for legacy projects. New project rework uses `iteration.py` and `djf.py feedback`.

Before reopening, consume version-matched review feedback, distinguish critique from observed evidence, and author an event with a reason. Run the controller; do not merely announce that it was consulted. `REVISIT` marks the target and its transitive dependents stale, increments their artifact-version counters, charges one rework unit per affected stage, and increments the originating decision revision. A journey change costs five units, a concept change three. Unaffected upstream artifacts remain valid.

`VALIDATE`: no substantive contradiction, new observed/reported/document evidence, or explicit human override; seek a discriminating test. Review notes alone are not research. `IGNORE`: stale artifact version or duplicate event ID. `ESCALATE`: non-low/unknown risk or unresolved constraints. `STOP`: safe provisional work reached budget or stagnation limit. Exhaustion with material/unknown risk escalates. Terminal state cannot automatically reopen.

Budgets cover revisions per decision, total dependent rework, stagnation cycles, elapsed minutes and reported tool calls. The controller checks only on invocation and trusts runtime usage reports. It cannot interrupt a stuck tool or enforce unreported spending. The host must checkpoint and impose its own wall-clock/tool deadlines. The legacy controller additionally retains per-stage re-entry budgets; the v1.3 runner uses total stage rework units rather than a separate per-stage setting.

An accepted human override can reopen a design choice but cannot change locked journeys, approved organization policy or exhausted budgets. A budget amendment requires a new human-approved policy version and explicit new run; retain the old run and record its lineage.

After REVISIT, regenerate only affected alternatives/artifacts and update their versions. Keep controller state and history. `run_project.py` is an initial-generation tool; the runner refuses an existing run folder, so use a new run folder only for an explicitly new run and preserve lineage. The feedback command writes a new output folder and carries previous state. Live regeneration scheduling is a host-agent responsibility.

Worked host-managed regeneration: `examples/forward-test/regenerate.py --out NEW_FOLDER`. It preserves the prior run and updates decisions.json, selection.json, run-status.json, artifact versions, prototype and history together. Real projects must do the same synchronization; the example is not a generic scheduler.
