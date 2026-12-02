# 06 — Scaling and iteration

Expansion signals (proposed, not achieved): (1) >=100 reviewed tickets, >=98% decision accuracy, zero observed critical errors and 100% required handoff recall; (2) >=80% draft acceptance and voluntary use over two weeks; (3) >=30% handling-time reduction with lower cost per resolved ticket and no worse customer outcomes. Validate each new queue's policies and held-out evaluations.

## Unit economics
Manual cost/ticket = mean minutes / 60 × fully loaded hourly rate.
Assisted cost/ticket = mean assisted minutes / 60 × rate + model charges + allocated infrastructure, monitoring, policy maintenance and incremental QA/rework not already included in time. Include rejected drafts, retries and escalations. Divide total spend by resolved tickets. Example only: $25/hour, 8 vs 5 minutes, $0.03 model + $0.04 allocated overhead yields $3.33 vs $2.15, approximately $1.18 potential capacity value per ticket. Not cash savings or measured results.

## Rollback
Stop AI use, return to manual policy workflow, preserve permitted diagnostic logs, identify prompt/model/policy/input failure, restore last approved compatible configuration (never stale policies), add regression cases, re-evaluate and obtain approval before restarting. Production feature flags and access controls are future requirements, not implemented here.
