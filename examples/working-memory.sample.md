# Working Memory (cross-session)

> Read by the agent at the start of every session; updated at the end.
> Autonomy: AUTO (agent may read/write directly).

## Density boundary

> **This file is a waiting room, not an archive.** Focus entries are cache —
> durable content must already live in the changelog / decision records, so
> deleting an entry loses nothing.
>
> - **Section budget**: "Current focus" <= **100 lines** (alert at 150; beyond that is drift,
>   reconciled by `tools/metabolism_check.py`)
> - **Entry contract**: each focus entry <= **15 lines** = one status line + conclusions + pointers.
>   Narrative and process detail do NOT live here — their home is the decision record.
> - **Only two exits**: **graduate** (promote into a long-lived home: spec / rules / knowledge base)
>   or **cremate** (delete; the changelog already has the full story).

## Current focus

<!-- agent meta-state only; one entry per thread; <= 15 lines each -->

- **2026-07-01 payment-retry redesign**:
    - Decided: retries move to an outbox table; the queue consumer becomes idempotent.
    - Decision record: `docs/decisions/2026-07-01-payment-outbox.md`; changelog entry filed.
    - Next trigger: load-test on staging before enabling the feature flag.

- **2026-06-28 search relevance experiment**:
    - Hypothesis: title-boost 2.0 is over-weighted; A/B shows +3% CTR on variant B.
    - Full analysis in `docs/experiments/search-boost-ab.md`; awaiting product sign-off.

- **2026-05-12 onboarding flow rewrite**:
    - The old three-step wizard was replaced by a single progressive form.
    - Shipped in v2.31; retro notes in `docs/retros/2026-05-onboarding.md`.
    - Follow-up log (this narrative belongs in the retro doc, not here —
      exactly the write-time violation the entry contract exists to catch):
      mobile layout bug fixed 5-20 after two reports from Android users,
      analytics event rename shipped with the data team's review,
      i18n strings for the new form translated and merged 5-22,
      accessibility audit passed 5-25 with two minor contrast fixes,
      stakeholder demo recorded and shared in the product channel,
      user docs updated to match the new single-form flow,
      feature flag removed 5-28 after a clean week of error budget,
      old wizard code deleted along with its snapshot tests,
      PM sign-off received and the launch retro scheduled,
      support macros updated for the new flow's terminology,
      metrics dashboard adjusted to track the new funnel steps,
      alerting thresholds retuned after the launch-week traffic shift.

## Pending decisions (one line each; delete the line when decided)

<!-- format: - [ ] item | pointer | parked-since -->
- [ ] adopt the new tracing SDK or wait for v2 | docs/decisions/tracing-eval.md | 2026-06-30
