# Decision log

| ID | Decision | Rationale | Status |
|---|---|---|---|
| D-01 | Use a small local policy set rather than RAG | Five policies fit directly in context | Implemented |
| D-02 | Deterministic reference engine + optional Claude draft | Prevent model from overriding explicit eligibility rules | Implemented |
| D-03 | Evidence-first presentation | Hypothesis: reps verify policy before trusting prose | Implemented as UI reveal; actual generation still occurs at analysis |
| D-04 | Compare search-only and evidence-first | May discover that search alone is sufficient | Planned |

## Hypothetical user-test iteration
If a representative spends more time verifying the draft than writing it, change the flow from draft-first to evidence-first. v0.1 tests evidence-first presentation, but does not delay generation. Test both variants and a search-only baseline; if evidence-first wins, consider a separate draft-generation request after confirmation. If search-only wins, remove the model step. This is a proposed hypothesis, not observed feedback.

## Actual observation log
Date: TBD. Participant: anonymized ID. Task: TBD. Observation: TBD. Decision: TBD. Evidence: TBD. Follow-up test: TBD.
