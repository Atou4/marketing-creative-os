---
name: performance-retro
description: Convert campaign/post performance into durable creative learnings and next experiments.
---
# Performance Retro

## Mandatory context
Read `01-Brand-Brain/MASTER-CONTEXT.md`, then only the selected brand’s context, relevant proof and approved corrections. Without a selected brand, stay generic. For channel work use `06-Platforms/Channel-Directions.md` and the relevant destination note.

## Truth
Never invent claims, testimonials, data, customer stories, partnerships, or product behavior.

1. State objective and metric.
2. Normalize for spend/reach/time when possible.
3. Compare angles, formats, hooks, persona, proof, CTA.
4. Separate observations from explanations.
5. Assign confidence.
6. Save scoped learnings privately. Update winner or loser records only when the comparison supports a decision.
7. Propose next experiments that preserve winners while testing a new dimension.

## Handoff

For known budgets, run the local calculator from the vault root when execution is available. Substitute the actual values in one unit. Example only — `python3 10-Agent-Skills/performance-retro/scripts/budget.py --cap 50 --settled 12 3 --reserved 8 --accepted 2 --quote 27`. Reconcile settled charges + reservations + available balance against the cap. If inputs are unknown, report what is missing. Never interpret an arithmetic check as permission to spend.

Join by asset version and run ID using `Templates/Production-Log.md`. Separate approval preference, production efficiency and audience response. Include failed costs once and retain missing values. Compare hooks within matched platform, objective, distribution and elapsed window. With sparse or incompatible data report inconclusive. Propose a scoped correction or a single-variable test. Keep cross-brand defaults unchanged without separate validation.
