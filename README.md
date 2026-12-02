# RefundAssist AI

**Policy-grounded refund response copilot | AI Product Management + Quality Engineering portfolio**

Support representatives lose time finding and interpreting refund policies. RefundAssist surfaces a recommendation and the exact policy evidence before exposing an editable customer response. A human remains responsible for every decision and message.

**Status:** v0.1 local prototype, AI-assisted starter implementation. Fictional policies and synthetic tickets only. No real user research, live model quality results, or production savings are claimed.

## Quick start (Windows / macOS / Linux)

Requirements: Python 3.10+ (3.12 recommended), Git, VS Code. No pip dependencies for the local prototype.

```powershell
python app.py
```

Open http://127.0.0.1:8000. On Windows, use `py -3 app.py` if `python` is not available; on macOS/Linux use `python3 app.py` if needed. Ctrl+C stops the server. Select a sample, analyze, review evidence, open the draft, edit, and record feedback. Feedback is session-only; record anonymized results in the pilot CSV manually.

## Two modes

- **Demo (default):** deterministic Python rules and fixed response templates. No API calls, no AI inference, no credentials. The agent must verify structured facts and select a review flag for discrepancies, exceptions or high-risk requests. Free-text is not interpreted in demo mode.
- **Claude (optional):** uses the Anthropic Messages API to draft from the reference recommendation. It can flag additional risk for human review. A structural validator rejects mismatched decisions or citations. Draft prose is not automatically verified for semantic accuracy. Mandatory handoffs use a fixed template. Use only synthetic data.

Set environment variables in the VS Code PowerShell terminal before starting the server. Use a valid model ID available in your Anthropic API account (not a Claude chat subscription).

```powershell
$env:ANTHROPIC_API_KEY = Read-Host 'Enter your Anthropic API key'
$env:ANTHROPIC_MODEL = Read-Host 'Enter your available Claude model ID'
python app.py
```

For bash/zsh, use `read -rs ANTHROPIC_API_KEY; export ANTHROPIC_API_KEY` (bash) or your shell's secure environment-variable mechanism, then `export ANTHROPIC_MODEL='your-model-id'`. Do not commit credentials. `.env.example` is documentation; the app does not auto-load `.env`. API usage can incur charges. Claude mode must be selected explicitly; provider failures return an error rather than silently falling back. This prototype is not a secure production service.

## Architecture

```mermaid
flowchart LR
  A[Agent enters verified facts] --> B[Python policy engine]
  P[Versioned fictional policies] --> B
  B --> C{Mode}
  C -->|Demo| D[Reference draft]
  C -->|Claude| E[Claude candidate draft]
  E --> F[Structural validation]
  F --> G[Policy evidence and human review]
  D --> G
  G --> H[Edit or reject draft]
```

The UI reveals the draft after evidence review; it does not defer the actual API call until review. This is a deliberate v0.1 simplification to test presentation order. A true two-stage API flow is a potential iteration.

## Test and evaluate

```bash
python -m unittest discover -s tests -v
python -m evals.run
```

CI runs the same offline commands. The fixtures cover boundary days, conflicts, missing information, untrusted instructions, and agent handoffs. Offline checks validate deterministic behavior, not LLM accuracy. Optional live regression (charges apply):

```bash
python -m evals.run --live --repeat 3
```

Record model ID, policy and prompt versions, latency, token usage, exact output, and human semantic review in a local, non-public evaluation log. Do not call structural pass rates AI accuracy. Expand the dataset and hold out cases before a real pilot.

## Product management artifacts

| Artifact | Purpose |
|---|---|
| [Product discovery](docs/01-discovery.md) | Problem, hypotheses, research plan |
| [Solution design](docs/02-design.md) | Search vs AI, guardrails, architecture decision |
| [PRD](docs/03-prd.md) | MVP scope, acceptance criteria |
| [AI evaluation plan](docs/04-evals.md) | Test strategy, quality gates, regression |
| [Pilot plan](docs/05-pilot.md) | Adoption, success metrics, rollback |
| [Scaling plan](docs/06-scaling.md) | Unit economics and expansion |
| [Decision log](docs/decision-log.md) | Trade-offs and proposed iteration |
| [Research template](research/user-test.md) | Actual user observation template |
| [Pilot log](analytics/pilot-log.csv) | Empty metrics collection template |
| [Security](SECURITY.md) | Limitations and trust boundaries |

## Portfolio walkthrough

1. Explain why policy retrieval and interpretation matter more than writing speed.
2. Demonstrate a routine case, conflict, and missing-information case.
3. Show the offline test suite and CI gate.
4. Run live evaluations with a configured API, inspect failures, and document results.
5. Observe a user, compare search-only versus assisted workflow, and update the decision log.

## Next steps before public portfolio release

Run locally, inspect and understand the implementation, add your own screenshots and demo recording, record actual evaluation results, and document your own design decisions and changes. Keep the repository private until reviewed. Do not publish employer policies, customer tickets, proprietary code or secrets. No claim of independently authored code or real-world performance is made by this starter.
