---
title: Nursery Pro — Approved Style (Eggy world)
tags: [marketing,creative-os,nursery-pro,visual-identity]
source_type: first-party
updated: 2026-12-25
---

# Nursery Pro — Approved Style: Eggy world

**Status:** chosen by the owner on 2026-12-25 from four directions. Use it for new Nursery Pro social creative unless a brief says otherwise. This approves the **look**, not any individual post: every creative is still a draft until human review.

## Layouts
| Layout | Use | Look |
|---|---|---|
| `scene` | covers, Reel open and close, demo invitation | Cream ground, large Eggy 3D scene at the bottom, dark headline in the open space above |
| `feature` | one real product feature | Flat teal, white headline, real screenshot in a phone, small Eggy window bottom right |
| `text` | a point with no honest screenshot (for example the Parent side) | Cream ground, headline and body, small Eggy window |

## Rules
- Tokens live in `creative/style.json`. Change them there, not in individual posts.
- Quicksand for Latin text, Noto Sans Arabic for Arabic.
- One headline per frame. The scene stays uncluttered, with no extra stickers or clip art.
- Never recolor or redraw Eggy, and never cover product UI with the character.
- Feature frames use real app screenshots. Do not mock a screen that does not exist.

## How to produce
Edit `creative/campaign.json`, then run `python3 13-Projects/Nursery-Pro/creative/render.py`. Output goes to `creative/out/` (not committed).
