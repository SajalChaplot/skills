# Independent synthetic onboarding example

This case imports original organization rules with no weights, keeps a separate extraction ledger and unapproved proposal, and uses an explicitly synthetic approval for test execution. It explores three journeys, three IA structures and three concepts. Every UX fit estimate remains a hypothesis.

Run from the skill folder:

```sh
python3 examples/forward-test/regenerate.py --out /path/to/new/onboarding-example
```

The example runs the initial comparison, invokes the controller on a synthetic concept contradiction, charges three dependent rework units, preserves run-001 and creates run-002 with a different chosen concept and persistent settings-summary prototype. It updates affected artifact versions, decision/selection/status files and history without resetting the controller. Its assertions check those invariants.

This is a concrete host-managed regeneration example, not a generic live regeneration service. Historical source locators in copied evidence record the isolated test inputs; they are provenance strings and are not accessed by the renderer. No real policy approval or user study is implied.
