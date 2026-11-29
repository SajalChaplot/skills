# Optional connected-document adapter

This is one renderer retained from v1.3.1, not the default design answer or a constraint on v1.4 exploration. Read REVIEW_ENVIRONMENTS.md before selecting it. A user may prefer another environment or complementary modes.

Within this adapter, the left rail is a continuous document outline; contextual references appear beside the active artifact and reflow on narrow screens. Pinned references and return controls retain context. Visuals and concise choice/why/trade-off can lead, with full original rationale and uncertainty inspectable. This fixed stream/reference-pane behavior is a compatibility implementation, not a universal review ontology.

Use `scripts/workbench.py --project PROJECT.json --decisions DECISIONS.json --inputs PROJECT_INPUT.json --out review.html`. It also builds full-record.html for the preserved manifest, policy editing and source records. Incremental workspace.py record remains supported; rebuild this view afterward. Version-bound review exports still feed ingest_reviews.py. Status is not policy or release approval.

The historical dossier/map/workbench comparison under examples/review-workspace-redesign is retained as an unvalidated prior decision, including its speculative spatial-navigation assumptions. It is not evidence that a document beats a canvas. New work must compare applicable mechanisms and jobs through the v1.4 protocol instead of inheriting that choice.
