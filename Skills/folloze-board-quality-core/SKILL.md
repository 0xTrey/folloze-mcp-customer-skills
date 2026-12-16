---
name: folloze-board-quality-core
description: Apply shared public-safe design, copy, interaction, responsive QA, analytics, and Folloze MCP publishing gates to every customer-facing Folloze board builder. Use after routing and throughout local build, review, save, and publish readiness.
---

# Folloze Board Quality Core

This skill is the portable production contract shared by all customer builders. It distills reusable design and QA lessons from the internal Demo Builder while excluding internal account systems, trackers, operator identities, and deal workflows.

## Required References

Use these at the matching stage:

- `references/source-design-dna.md` before visual design for external brands, using the validated Brand Harvester bundle as the evidence source.
- `references/brand-fidelity-gate.md` before CSS/native styling and again during rendered QA. It separates corporate, product/sub-brand, event/campaign, and co-brand systems; captures source-measured component families; assigns each surface to one system; and requires artifact-bound desktop/mobile computed or structured evidence.
- `references/experience-shapes.md` before layout or interaction selection.
- `references/buyer-experience-quality-gates.md` before local review and again before MCP save.
- `references/mcp-publishing-preflight.md` before any Folloze save or publish action.
- `references/content-item-experience-contract.md` whenever a buyer-facing article, PDF, report, deck, video, recording, case study, or guide is added to the experience.
- `references/defensive-layout.md` when building or revising layout, then during rendered QA. Test changing content and failed assets as well as the default view.
- `references/product-illustrations.md` only when the requested experience needs a product illustration or authored animation. Stageshow is an optional specialist, not a required board dependency.

For a Folloze-owned page, `$folloze-brand-kit` replaces external Source DNA capture. Its visual and voice references remain the brand authority.

## Native custom branding

When native sections or a hybrid native shell need custom branding in theme-controlled components, invoke `$folloze-theme-builder` automatically before styling. Read `reference/native-board-routing.md` from that installed skill and pass the existing brand evidence, target theme, and task authority. Reuse a verified matching theme; skip this route for HTML-only or logo/copy/layout-only changes. Keep native construction and the existing save/publish boundaries. If the skill is unavailable, report the theme-stage gap and continue independent work.

## Content and overlays

For verified same-board items use [native Lightbox](../folloze-native-content-lightbox/SKILL.md). Review the [visitor overlay policy](references/visitor-overlay-policy.md) before building and at release. Preserve required verification, consent and accessibility controls. Avoid unsolicited marketing overlays. Check actual visitor behavior independently of a settings readback.

## Production Sequence

1. Confirm the router handoff: motion, brand owner, approved strategy, brand evidence, selected builder, conversion job, and every distinct visual source system needed by the composition.
2. Write the message spine and proof plan. Every visible factual claim must trace to user-approved material or a public source.
3. Choose one experience shape and record the section order, first-viewport signal, navigation approach, proof requirements, and final CTA.
4. Build in the selected construction mode: portable HTML source, native section/item/rule configuration, or a bounded hybrid. Never silently switch modes. Keep durable source and receipts in the active Git repo.
5. Apply the Content Item Experience Contract to every in-scope content item. Normal navigation, contact, demo, and footer links are not content items under this contract.
6. Complete the Brand Fidelity Gate before styling: map each surface to one source system and capture every component family the page will use. Then implement named, source-traceable design tokens. Make every visible control functional, accessible, and analytically meaningful.
7. Render and visually inspect desktop near `1440 x 900` and mobile near `390 x 844`. Compare them with the authoritative source captures and verify each used component family through computed styles or structured native readback. Add `320`, `375`, `414`, and `768` width checks when tooling allows.
8. Apply the defensive layout checks, then fix copy, links, interactions, overflow, placeholders, dead controls, contrast, focus, reduced motion, and asset failures. Record actual checks and uncovered cases in the existing QA receipt.
9. Run the MCP preflight only when the user asked to save, publish, update, or push to Folloze.
10. After save or publish, verify each returned state independently. Never infer public deployment from a successful save.

## Demo building and revisions

For campaign, account, field-event or native industry examples, load [demo experience improvements](references/demo-experience-improvements.md). It covers mode choice, accepted baselines, pack differentiation, content planning, proof and incremental revisions. Use [component recipes](references/component-recipes.md) with the [brand fidelity gate](references/brand-fidelity-gate.md), and the [content item contract](references/content-item-experience-contract.md) for readers.

The portable `scripts/experience_quality.py` validates evidence manifests, lists review/public URLs with separate states, and plans a scoped JSON patch. See [the example](examples/experience-quality.json). It never writes to a board. Run from this skill directory or resolve paths relative to its installation. Existing production records can supply the same fields; do not create a parallel approval process.

## Hard Stops

- A material audience, offer, construction-mode or external-action decision is unresolved. Carry existing user authority and approved strategy forward within scope.
- The required brand source is missing or invalid.
- A product/sub-brand, campaign/event, or co-brand system is visibly distinct but lacks its own evidence, surface assignment, or component-family measurements.
- The rendered brand-fidelity report lacks desktop/mobile computed or structured checks, source comparison, or the current artifact/configuration hash.
- A claim, customer name, logo, metric, quote, or proof point cannot be sourced.
- The local page has broken controls, placeholder links, horizontal overflow, unreadable content, or unverified assets.
- The current MCP guide, authentication state, theme decision, or save target is unclear.

## Completion Report

Report the local source path, selected shape, strategy approval, brand source systems, brand-fidelity report and artifact hash, QA evidence, MCP preflight status, board identifier if returned, edit URL if returned, and public deployment verification as separate fields.
