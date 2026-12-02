# 05 — Launch and adoption

Proposed pilot: one rep, one queue, synthetic or formally approved de-identified tickets. Shadow mode first, then reviewed drafts. Real customer data requires security, privacy and business approval not provided by this starter.

## Readiness checklist
- [ ] Confirm baseline and approved policy owner.
- [ ] Pass offline checks and reviewed live evaluation gates.
- [ ] Validate privacy, access controls, incident process and human escalation owner.
- [ ] Train agent on evidence review and manual fallback.
- [ ] Define metrics and collect anonymized feedback.
- [ ] Start shadow mode; review all outputs before any operational use.

## Proposed metrics
Mean handling time (including review, handoffs and rework) vs matched manual baseline: >=30% improvement. Draft acceptance (used unchanged or with minor edits / generated drafts): >=80%. Independently reviewed decision accuracy >=98%; zero observed critical errors; mandatory handoff recall 100%. Report sample size and confidence limitations. Track reopens and customer outcomes if available.

## Pause / rollback
Any critical error, data exposure, unauthorized promise or missed required handoff: stop assisted use immediately and revert to manual process. Investigate and re-run regression before restarting. Acceptance <60% over 20 drafts or no meaningful time savings: reassess workflow. No expansion if quality thresholds fail. A local prototype is not approved for production.
