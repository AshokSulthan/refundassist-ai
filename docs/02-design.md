# 02 — AI solution design

| Approach | Strength | Risk |
|---|---|---|
| A: Better policy search | Simple, auditable, no model cost | Rep still interprets policy and writes reply |
| B: Grounded draft | Combines evidence and response assistance | Model may introduce unsupported claims |

Choose B as a constrained experiment, not a foregone conclusion. Use a small versioned policy file and deterministic reference decisions; Claude is optional and drafts from evidence. Search-only is a comparison arm (manual policy list/search in v0.1). If A performs as well, prefer A.

## Permissions
Read synthetic verified facts and approved fictional policies; recommend eligibility; draft editable text. No tools for refunds, customer messages, records, policy changes or external actions. Agent selects discrepancy/exception/fraud/legal/dispute flag. Missing facts prompt clarification. Unresolved policy conflicts require supervisor review. Claude can flag additional risk; it cannot override a reference decision with an eligibility decision. A human checks every draft.

## Trust boundaries
Browser → loopback Python server → optional Anthropic API. Ticket text is untrusted. Policy evidence is controlled locally. The server validates input and model output structure. This is not a production security boundary; semantic model output and customer data require additional controls. See SECURITY.md.
