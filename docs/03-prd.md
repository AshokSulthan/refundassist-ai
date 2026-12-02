# 03 — MVP product requirements

**Version:** 0.1 | **Audience:** one support representative, one synthetic refund queue.

**User story:** As a support rep, I want a cited eligibility recommendation and editable draft so I can resolve refund requests faster without inventing policy.

| ID | Acceptance criteria |
|---|---|
| FR-01 | Enter synthetic message and verified days/category/condition; invalid values rejected |
| FR-02 | Show one of ELIGIBLE, NOT_ELIGIBLE, NEEDS_INFORMATION, ESCALATE |
| FR-03 | Display exact policy evidence and missing facts; no invented citations |
| FR-04 | Conflicting clearance and defect rules escalate |
| FR-05 | Agent flags exceptions, discrepancies, fraud/legal/payment disputes for escalation |
| FR-06 | Evidence shown before draft is revealed; agent can edit, copy or reject |
| FR-07 | No automatic send or refund; human review required |
| FR-08 | Demo mode works offline; optional Claude mode fails visibly if unavailable |
| FR-09 | Feedback recorded in session; manual pilot log for persistence |

Nonfunctional: target live response generation under 10 seconds (not measured), accessible labels, no credentials in browser, no stored ticket data, local-only. Out of scope: CRM, actual refunds, RAG, autonomous actions, multi-user auth, production deployment.

## Three sample inputs
- Standard unopened, delivered 10 days ago → ELIGIBLE, REF-001.
- Clearance verified defective, delivered 20 days ago → ESCALATE, REF-003 and REF-004.
- Unknown date, category and condition → NEEDS_INFORMATION, REF-005.

Rule: no eligibility decision if required facts are missing; no invented precedence for conflicts. Agent flags risky cases before analysis. The demo does not infer facts from prose.
