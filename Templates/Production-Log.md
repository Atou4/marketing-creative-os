---
title: "Production log and correction record"
tags: [marketing, creative-os]
updated: 2026-12-22
status: draft
---

# Production log and correction record

Copy into the selected private campaign. One operator reconciles spending. For a single unpaid draft, record the asset and decision only. Use stable IDs to join the tables. Blank means unknown. Enter zero only when confirmed.

## Run

For known budgets, run the local calculator from the vault root when execution is available. Substitute the actual values in one unit. Example only — `python3 10-Agent-Skills/performance-retro/scripts/budget.py --cap 50 --settled 12 3 --reserved 8 --accepted 2 --quote 27`. Reconcile settled charges + reservations + available balance against the cap. If inputs are unknown, report what is missing. Never interpret an arithmetic check as permission to spend.

| Run / brief version | Date / owner | Model or method | Quote / cap / unit | Attempts incl. failures | Actual credits | Actual currency cost | Edit minutes | Status |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

Before another paid job, subtract settled costs and outstanding reservations from the approved cap in its own unit. Reserve the quoted maximum once per job. Replace its reservation with the actual charge on settlement. Stop on missing quote, unreconciled charge, exhausted attempts or insufficient funds. Never convert credits to money without the applicable rate.

## Assets and copy

| Asset / version | Run | Parent / source IDs | Channel / angle / hook | Clean master + export | Copy ID / CTA | Rights + disclosure | Decision / reason |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Store reusable copy with exact wording, proof ID, allowed scope, locale and expiry. Track editable and clean versions as supporting files. For approval counts, use one accepted final per intended deliverable. Do not count backups, alternative crops or intermediate frames as extra wins.

## Decision memory

| Correction ID | Asset | Before → after | Why and where it applies | Owner / approved date | Check next run / supersedes |
|---|---|---|---|---|---|
| | | | | | |

Example only — C02, video v1, generated title card → approved vector overlay, distorted mark on final frame, pending review, verify at full size on v2. Apply a confirmed correction only inside its recorded scope. Preserve rejection history.

## Performance and cost

| Asset / version | Publication / window | Audience / paid or organic | Raw numerator / denominator | Comparison / caveat | Next decision |
|---|---|---|---|---|---|
| | | | | | |

Compute production cost per accepted deliverable from the sum of unique run charges including rejected attempts divided by the number of distinct accepted deliverables. Keep media spend, labor and generation charges separate. With no accepted result, report spend and zero acceptances. With unknown costs, report a partial total and label it incomplete.

**Worked arithmetic, hypothetical** — A 60-credit cap has 18 settled and 22 reserved. Only 20 remain, so hold a 25-credit request. If the reserved job settles at 16 credits, total spend is 34 and 26 remain. Two accepted deliverables from these jobs cost 17 credits each on average. Sales impact is still unknown.
