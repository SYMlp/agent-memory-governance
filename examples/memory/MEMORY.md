# Memory index

> One line per memory file. This index is what gets loaded into the agent's
> context each session — pointers only, never the memory bodies.

- [Prefer uv over pip](feedback_prefer-uv-over-pip.md) — read before installing Python deps; user corrected pip usage twice; uv is the project standard
- [Staging DB access path](reference_staging-db-access.md) — read when the task needs staging data; connection goes through the bastion alias, never direct
- [Search relevance experiment line](project_search-relevance-experiments.md) — read when the user says "the search experiment / relevance work"; A/B history and current hypothesis
