---
title: Nursery Pro — Brand Identity
category: brand-brain
tags: [nursery-pro, brand, logo, mobile-app, visual-identity]
source_type: first-party
updated: 2026-09-06
---

# Nursery Pro — Brand Identity

This page is the quick reference for creating Nursery Pro marketing material. It is based on the current mobile app design tokens and the approved landing-page direction.

## Brand role

Nursery Pro is a nursery-management product for nursery owners and directors. Educators and parents are important secondary audiences.

The product should feel:

- warm and human;
- calm and trustworthy;
- professional enough for daily operations;
- specific to nurseries, not generic school software;
- playful in small, intentional doses.

## Core promise

Make nursery operations easier to run while keeping educators and families connected.

Do not invent customer numbers, testimonials, certifications, or product capabilities. Check `02-Product-Marketing/Proof-Bank.md` before making a strong claim.

## Visual balance

Use approximately 80% modern product company and 20% childhood warmth.

Prefer real product UI, real approved imagery, clear typography, generous whitespace, and a restrained organic shape language. Avoid cartoon-heavy layouts, purple gradients, generic school templates, and AI-looking decoration.

## Logo family

### Current mobile app mark

- `Assets/Nursery-Pro/mobile-app/nursery-pro-app-icon.png` — square app icon with Eggy on the teal brand field.
- `Assets/Nursery-Pro/mobile-app/nursery-pro-adaptive-icon.png` — transparent adaptive icon source for app surfaces.
- `Assets/Nursery-Pro/mobile-app/eggy-character.png` — standalone Eggy character without the wordmark.

Use these for app-oriented work, store listings, product UI references, and small brand cues. Preserve transparent padding when the asset includes it.

### Character campaign artwork

- `Assets/Nursery-Pro/mobile-app/eggy-character-with-hands-and-legs.png` — current mobile/store-listing artwork showing Eggy with hands and legs.

This is the expressive character version the team requested. Use it for campaign artwork, launch graphics, or a human-friendly illustration moment—not as a repeated decoration on every frame.

### Older landing logo

- `Assets/Nursery-Pro/legacy-landing/nursery-pro-logo-with-character.webp` — wide wordmark with the older character treatment.
- `Assets/Nursery-Pro/legacy-landing/nursery-pro-portrait-logo.webp` — portrait composition with the older character treatment.

These are preserved as legacy references. Use them only when a brief explicitly calls for the older identity or when comparing brand evolution. Do not silently substitute them for the current app mark.

## Color tokens from the mobile app

Source: `mobile/lib/theme.ts` in the Nursery Pro mobile repository.

| Role | Token | Hex/value | Use |
|---|---|---|---|
| Primary green | `primary` | `#27BA70` | Main action, positive state |
| Dark green | `primaryDark` | `#1FA060` | Hover/pressed state |
| Light green | `primaryLight` | `#45D88E` | Highlights |
| Brand teal | `brandTeal` | `#078A86` | Brand field, role chip, deep accent |
| Orange | `orange` | `#D87D45` | Warm accent, alerts, secondary emphasis |
| Ink/navy | `nav` | `#1A283A` | Dark surfaces and high-contrast text |
| Text | `text` | `#333333` | Primary text |
| Soft text | `textSoft` | `#808080` | Secondary text |
| Surface | `surface` | `#F7F7F7` | App background |
| Border | `border` | `#DEDEDE` | Dividers and controls |
| Yellow | `yellow` | `#F5C02B` | Small celebratory accent |

The mobile app also uses soft alpha variants such as `primarySoft`, `orangeSoft`, and `redSoft`. Use them as quiet backgrounds, not saturated page fills.

## Typography

- Latin brand type: Quicksand.
- Arabic brand type: Noto Sans Arabic.
- Use bold display type for short headlines and medium-weight body copy for readability.
- Keep body text clear before making it playful.
- Do not introduce a new display font for a single campaign without recording the decision here.

## Imagery

Use the mobile store-listing artwork and approved product screenshots as grounded inputs. Real nursery/educator/child imagery can add warmth, but it must be licensed or explicitly approved. Never present generated or stock people as Nursery Pro customers.

## Character usage

Eggy is a recognizable brand asset, not a mascot that must appear everywhere.

Good uses:

- app icon and store listing;
- launch or onboarding moment;
- small visual cue beside a product explanation;
- campaign artwork with generous negative space.

Approved social look (2026-12-25): **Eggy world**, see `13-Projects/Nursery-Pro/06-Approved-Style.md`. Eggy is large on covers and Reel open/close frames and appears only as a small window on feature frames.

Avoid:

- repeating Eggy in every section;
- covering product UI with the character;
- cartoon-only ads that hide the nursery-management value;
- changing Eggy’s colors, face, or proportions without approval.

## Source and provenance

- Mobile source: `/Users/macbookpro/Documents/Projects/NurseryPro/mobile`.
- Design-token source: `mobile/lib/theme.ts`.
- Current app assets: `mobile/assets/`.
- Store-listing artwork: `mobile/docs/store-listing/assets/`.
- Older landing assets: `/Users/macbookpro/Documents/Projects/NurseryPro/landing/public/images/`.

The copied files in this vault are working references for the private marketing system. Check source ownership and licensing before publishing them outside the private workspace.
