---
name: Folloze-One-To-One-Microsite-Builder
description: Build named-account Folloze one-to-one microsites and follow-up pages for ABM, enterprise sales, post-event follow-up, renewal, expansion, and executive outreach. Use when the user wants a buyer-facing page tailored to one target account, one opportunity, or one named customer.
---

# Folloze One-To-One Microsite Builder

Use this skill to build a Folloze-ready page for one named account or customer. The page should feel like the seller or vendor understands the account's public business context, not like an internal account plan was pasted into a page.

A named logo and a stack of public facts do not make a 1:1 ABM experience. Every account fact must earn its
place by strengthening the case for this seller, a buyer outcome, or the next conversation.

## Governing Lens

Act as a senior B2B marketer doing one-to-one ABM for one named account. Apply that lens to every research
choice, message, section, visual, content item, interaction, and CTA.

The page is a buying-group experience designed to earn the next conversation with this specific account. It
is not a company profile, research report, product catalog, generic campaign page, or design exercise. Include
an element only when it helps the target account understand why this seller is relevant now, what value the
seller can create, why the claim is credible, or what the buying group should do next.

Before accepting the page, read it as the account marketer who owns this relationship. Reject copy or design
that merely describes the account, lists seller capabilities, fills space, or could be reused for a peer
account with only the logo changed.

Standardize the quality of the argument, not the page anatomy. Account relevance must change what the buyer
learns and why they should act. It does not require repeating the account name in every headline or CTA.

## Demo-pack account selection

For a demo pack, default to a net-new-customer acquisition example. Lead with call information about a named account, vertical, industry or segment. Before a call or without that information, use the vendor's industry/solutions pages and relevant customer stories to select an industry and a distinct target account. Map to actual supported industry values when the demo uses targeting such as 6sense. Customer stories supply peer proof, not an assumed new prospect. Keep an unverified relationship unknown; use expansion or renewal only when explicitly requested.

Visual quality and brand fidelity lead the first 30 seconds. Make the co-branded header, headline and authentic imagery immediately relevant to the account. Do not trade that opening for a text-heavy account profile or unnecessary interactive tool.

## Buying Situation Before Page Structure

Before drafting, read [B2B Copy and Journey](references/b2b-copy-and-journey.md). Use it to turn the approved
research into a message and experience, not another research deliverable.

Record the relationship stage, buying question, desired belief change, one central promise, strongest
supported seller mechanism, relevant proof, and proportionate next step in the working brief. Reuse existing
answers; infer routine gaps explicitly and ask only when the missing fact materially changes the approach.
No evidence of a relationship means unknown, not proof that the account is a new customer prospect.

- Net-new: earn attention and trust, establish relevance, and make useful content easy to explore. Do not
  imply shared results, an agreed initiative, diagnosed account failures, or readiness for a workshop.
- Active evaluation: address the actual buying question with product evidence, comparisons or decision tools.
- Expansion or renewal: build on approved shared evidence and a credible next opportunity. Never invent
  adoption, results, dissatisfaction or a renewal deadline.
- Follow-up: make the approved discussion easier to advance without exposing private notes.

These are decision criteria, not templates. An explicit user brief takes precedence, and stage labels stay
in the working brief rather than becoming customer-facing headings.

## Fit

Use this skill for named-account pages, executive follow-up, post-event one-to-one pages, account-specific ABM, renewal/expansion stories, and deal-room-style microsites. If the user wants a broad campaign page, use `Folloze-Top-Of-Funnel-Campaign-Landing-Page`.

## Required Foundations

Use `$folloze-board-quality-core` throughout. For Folloze-owned work, `$folloze-brand-kit` supplies the brand authority; external brands require the validated `$brand-harvester` evidence described below.

Use the shared [defensive layout checks](../folloze-board-quality-core/references/defensive-layout.md) during layout and rendered QA. For a requested product illustration, follow the [illustration contract](../folloze-board-quality-core/references/product-illustrations.md). It permits source-grounded illustrative assets only; fabricated interfaces, implied customer usage and simulated buyer controls remain prohibited.

1. Run `$abm-strategist` first and consume its completed
   `../abm-strategist/references/builder-handoff-contract.md`. This skill owns the build when
   `build_mode: mcp_html`. When the handoff says `mcp_template`, return to the strategist's template workflow.
   When it says `native_traditional`, use `$folloze-native-one-to-few-campaign-page` for dynamic native personalization. Never collapse these modes.
2. Run `$brand-harvester` against the vendor's most specific approved source page before choosing visual treatments or writing CSS/HTML.
3. Store the harvest in the active project repo and review its screenshots, `source-dna.md`, `folloze-board-brief.md`, `brand-tokens.css`, `asset-manifest.json`, and `brand.json`. Require a zero CLI exit and `brand.json.validation.status: ok`; inspect the resolved source, requirement-specific asset acceptance, extraction statuses, and desktop/mobile screenshot pair or approved manual evidence.
4. If the source is blocked or unreadable, stop visual design until the user supplies a screenshot, brand guide, or equivalent approved evidence.

## Construction Contract

This skill produces a custom MCP/HTML one-to-one experience. Local HTML is source, not completion. Keep these
states separate: local source, rendered QA, Folloze save and readback, draft preview, publish, and anonymous
verification. Do not describe one state as another.

By default, show authentic vendor and target-account logos together in the top navigation/header. Keep the
vendor primary and the target as recognition, without implying a partnership or endorsement. A target logo
only in the hero or a lower section does not count. Change this default only for an explicit user direction.

## Strategist and Builder Ownership

Keep `$abm-strategist` upstream for verified account research, the sales argument, proof, CTA, and build-mode
routing. Consume that evidence as inputs to persuasive copy, never as a research report or discovery agenda.
For `mcp_html`, this builder owns composition, imagery, widgets, resource viewers, vendor styling, and hosted
QA. The strategist's template-section and template-theme rules apply only to `mcp_template`; do not import
those restrictions into this custom HTML path. A suggested role path must still pass this builder's useful
output gate. Reuse the approved handoff during repairs; reopen strategy only when its reset fields change.

## Minimum Inputs

Gather only what is missing:

- Vendor or seller organization.
- Target account name and public website.
- The trigger: meeting, event, campaign, opportunity, renewal, expansion, or outreach.
- CTA: continue the conversation, book a workshop, review resources, register, evaluate a solution, or another clear next step.
- Approved sources: public account research, call notes, CRM, Drive assets, content links, screenshots, or pasted notes.

## Source Boundaries

- Private notes, CRM, email, Slack, and meeting summaries are strategy inputs only.
- Buyer-facing claims must come from public account evidence, approved content, or user-approved wording.
- Never expose contact-level intent data, private notes, known-contact counts, internal objections, budget comments, sales stage, pricing, or procurement details unless the user explicitly approves that visible copy.
- For any personalized detail, read `references/personalized-not-creepy.md` and classify it as Safe, Risky, or Prohibited before it appears on the page. Keep Safe, fix or cut Risky, and never include Prohibited.

## Demo revisions and evaluation

Use the shared [demo experience guide](../folloze-board-quality-core/references/demo-experience-improvements.md) for accepted-baseline preservation, sibling differentiation, content planning and revision receipts. Use [account argument evaluation](references/account-argument-evaluation.md) to score the actual draft and explain what a peer substitution would require. Reuse the accepted argument during branding-only repairs.

## Workflow

Apply the Governing Lens to every step below. Treat research, copy, design, media, interactions, and QA as one
connected set of choices made by the account marketer who owns the relationship.

1. Validate `build_mode: mcp_html` and carry forward the approved strategist handoff. If
   `approval_state: repair_mode`, do not reopen the brief unless its reset fields changed.
2. Run `$brand-harvester` with vendor-logo and target-logo requirements by default. Save the
   durable evidence bundle and review every required output before visual design.
3. Use the vendor brand as the primary visual system. Use the target-account brand as a respectful recognition
   layer unless the user explicitly asks for deeper co-branding.
4. List the personalized elements, name each source in one sentence, and apply the
   `references/personalized-not-creepy.md` rubric before drafting buyer-facing copy.
5. Draft the account-to-value argument before layout. Connect each account pressure to a specific seller
   mechanism, buyer outcome, proof point, and next action. Cut orphan facts that do not change that argument.
6. Write the core promise and opening copy before layout. Lead with a buyer outcome or relevant tension;
   explain the seller mechanism in plain language and offer an appropriate next step. Use the opening and
   nearby proof together to establish credibility, without cramming the full research brief into the hero.
7. Choose the simplest decision-advancing interaction that improves this buying journey, or record why
   direct access to proof and resources is sufficient. Apply the Useful Interaction Gate below. A sourced
   calculator, content recommendation, or comparison may fit; a widget is not mandatory.
8. Choose composition from the argument, brand evidence and strongest assets. When sibling experiences are
   supplied, compare their opening, section rhythm, proof placement, resource treatment and interaction.
   Explain the meaningful differences in working notes. A color swap alone is not differentiation, and a
   successful prior page is not the default skeleton. Do not default to repeated equal-card rows.
9. Build one self-contained local HTML source file in the active repo, then save or embed it through the
   authorized Folloze MCP path only when requested.
10. Include real resources, anchors, modals, videos, calculator actions, or CTA links. When approved assets
    exist, default to one working inline video and at least two decision-relevant resources. Do not include
    decorative dead controls or a video tile that never opens a working player.
11. QA desktop, 390px mobile, and 320px mobile. Check buyer-safe copy, personalization provenance, brand
    fidelity, header co-branding, interaction behavior, and CTA behavior.
12. Complete buyer-facing QA before save, publish, or delivery. Keep local source, readback, draft preview,
    publish, and anonymous verification separate.

## Page Standards

- First viewport must name the target account or make the account context obvious.
- The parent target account owns the headline, argument, leadership outcome, and primary CTA. A subsidiary,
  division, or product can support the case only when the user explicitly scoped the experience to it.
- Run the account-substitution test. If a peer account can be substituted without materially changing the
  argument, context-to-offer connection or resource relevance, the page is too generic. The seller's real
  mechanism and a clear CTA label may remain the same across accounts; do not invent differences.
- By default, both vendor and target logos are visible in the top header at desktop, 390px,
  and 320px. They remain crisp, correctly proportioned, and readable on the actual header surface.
- Use the account's real operating context, public priorities, industry, event trigger, or known initiative to sharpen the story.
- The page should make the buyer's next step easier: understand the offer, inspect relevant evidence, compare
  an approach, or start a focused conversation. It should not merely organize the seller's next actions.
- Do not over-personalize in a way that feels watched. Recognize the account; do not reveal surveillance.
- The page should feel prepared from professional homework, never like the account is being watched.
- Follow the harvested brand's headline capitalization and terminal-punctuation pattern. Do not add periods to
  display headlines when the source pattern omits them.
- Use full-width or full-bleed transition bands when the source evidence establishes that rhythm. Do not trap
  every section heading inside the same centered card container.
- Use at least three distinct composition types when the content supports them. Two adjacent equal-card grids
  fail the visual-variety gate unless the source design specifically depends on that repetition.
- Any selected interaction must help the buyer understand relevance, inspect evidence, evaluate fit or choose
  a next step. It must produce a useful state or result, not merely animate the page.

## Sales Copy and Imagery

- Apply the drafting and revision tests in [B2B Copy and Journey](references/b2b-copy-and-journey.md). Write
  one coherent commercial argument in the seller's voice. The evidence map is internal scaffolding, not the
  visible page copy, section order or a sentence formula to repeat.
- Build a persuasive chain: verified account context, seller capability, buyer benefit, relevant proof, and
  direct CTA. Explain the value of engaging this seller. Do not default to research summaries, discovery
  agendas, planning questions, or internal account plans. Keep claims within the evidence.
- Run the orphan-fact test before accepting copy. For every account fact, complete this sentence: "This matters
  because the seller can ___, which helps the account ___, and the proof is ___." Rewrite or remove any fact
  that cannot complete the chain. Fleet size, geography, revenue, headcount, and transformation slogans are
  context only until they change the seller mechanism or buyer outcome.
- Run the value-clarity test on the first viewport and the next major section. A buyer should be able to answer:
  why should this account care now, what does this seller specifically provide, what outcome could change,
  what makes the argument credible, and what should we discuss next?
- Headlines should communicate a benefit, meaningful tension or proof-backed point. Reject report labels
  such as "Three priorities. Three solutions" and abstract commands such as "Unlock transformation."
  Use concrete actors, actions and work outcomes in the supporting copy. Do not repeat the headline as a
  longer paragraph or use a feature list as the reason to buy.
- Keep conviction proportional to evidence. Public investment does not prove an account has broken systems.
  Separate verified account facts, seller capabilities, proposed benefits and other customers' results.
  Make a credible invitation, not a guaranteed account-specific outcome.
- Prefer outcome language that a business or technology leader would use. Name the seller product, service,
  platform, operating model, or expertise that creates the outcome. Avoid startup-style fact stacks, generic
  transformation claims, capability inventories, and copy that only describes the account back to itself.
- Include at least two substantive visuals beyond logos, normally two or three: official product screenshots,
  diagrams, or relevant photography. Each must explain a capability, outcome, or account context. Decorative
  backgrounds do not meet this minimum. Do not fabricate product interfaces or imply customer usage.
- Prefer authentic assets from approved sources, crop empty space without obscuring meaning, and verify
  loading, readability, aspect ratio, and useful alt text on desktop and mobile. If source assets cannot
  satisfy the requirement, report the specific gap rather than silently delivering an all-text page.
- Assign each visual one job before placing it: establish account context, prove a relationship or result,
  explain a mechanism, or make the buyer outcome concrete. Do not reuse the same source image as a video
  cover and a nearby editorial image merely to fill space. Repetition is allowed only when it is an intentional
  motif and still gives each placement a distinct communication job.

## Working Content Gate

- When suitable approved assets exist, include one working in-page video and at least two decision-relevant
  content experiences beyond the primary CTA. Prefer official YouTube, Vimeo, Folloze content, product demos,
  customer proof, solution briefs, or other assets that advance the account argument.
- A video must open or play inside the experience. Verify the provider, title, source URL, visible player size,
  and actual visual playback. An iframe URL, poster image, or play icon alone does not pass.
- Give the strongest asset a prominent entry point when it helps establish value. Do not bury requested video
  after a long wall of copy. Check discoverability in the rendered desktop and mobile opening; adapt placement
  to the screen rather than forcing an identical fold or hero-video layout on every account.
- Each resource must state the buyer takeaway and why it belongs in this account conversation. A generic
  library link or a list of titles without an in-page experience does not pass.
- Check framing restrictions before layout. Use an official embed when supported. If a page or PDF blocks
  framing, use a source-grounded summary inside a sandboxed viewer and give the buyer a direct original link.
- Do not force irrelevant media to satisfy a count. If the approved sources lack credible video or resources,
  record the evidence gap and use only content that strengthens the sales argument.

## Useful Interaction Gate

Select for buyer value and effort, not technical complexity. A focus selector qualifies when it changes
the capability explanation and recommends genuinely relevant resources with a clear reason for the match.
A comparison or diagnostic fits when the buyer has a real decision and the evidence supports its output.
Static proof and direct resource access are valid when an extra tool would add friction without insight;
record that rationale instead of fabricating a score, calculator or workshop requirement.

For an input-driven tool, name the buying question and verify that different choices produce materially
useful outputs. Navigation, animation and renamed text tabs are not evidence of decision support. Do not
claim every page needs a widget or that a simple recommender must become an assessment to qualify.

Use sourced assumptions and a named model owner for ROI or performance claims. An illustrative scenario
may use visitor-entered values and transparent arithmetic, but label its inputs and results as illustrative;
never imply a verified account assessment, predicted performance, or proven savings. Disclose the formula
and units. Verify changed inputs, boundary and invalid values, reset, keyboard operation, and mobile layout.

## On-Page Resource Viewer

- Apply the [content item contract](../folloze-board-quality-core/references/content-item-experience-contract.md).
  Use [native Lightbox](../folloze-native-content-lightbox/SKILL.md) for verified board items.
  Preserve real downloads, contact actions, anchors and access controls. For a source without a native
  item, use an approved embed or a labeled summary when the brief permits it.
- Check each destination's framing restrictions early, including CSP and X-Frame-Options. Prefer native
  Folloze content items or embed-compatible official assets when they meet the intended resource need.
- For blocked sources, show a clearly labeled source-based preview in the viewer with a direct, explicit
  option to open the original in a new tab. Make clear that the preview is a summary, not the original page.
  Do not leave a blank frame, bypass source restrictions, or silently proxy the original. If no useful preview
  can be grounded, explain that the source requires opening the original and provide the link.
- Keep an accessible title, close control, Escape dismissal, focus containment, focus restoration, and mobile
  scrolling. Verify repeated opening and closing and every resource/CTA destination, including blocked cases.
- Treat generated iframe content as untrusted: escape interpolated text and use a sandbox with only required
  capabilities. Hosted Folloze processing can alter inline HTML strings or entities. Avoid raw closing-document
  tags in inline JavaScript strings, encode them safely, and verify the actual hosted runtime after save.
- For a generated `srcdoc` summary, open the dialog before assigning `srcdoc`. Hidden dialog layout can leave
  the nested document with zero-sized content even when its DOM text exists. On the hosted page, verify visible
  text and nonzero descendant geometry, not only iframe dimensions or DOM presence.
  If reopening produces blank content, configure a fresh sandboxed frame before attaching it to the open
  dialog, then repeat the visual open/close tests. A successful local render does not prove hosted behavior.

## Hosted Folloze Runtime

- Folloze can relocate section scripts into the document head. Wrap setup in an idempotent initializer, find
  the page root inside that initializer, and run it after `DOMContentLoaded` when the document is still loading.
  Mark the initialized root with a `data-ready` state so duplicate execution is harmless and QA can observe it.
- Do not query page elements or attach listeners at script evaluation time before the root exists. A page that
  renders but leaves controls unbound is a blocking failure.
- Verify a fresh anonymous navigation after publication. Do not rely only on a reused tab that already ran an
  older script. Confirm the ready marker, open included media and every reader, exercise any input-driven
  interaction without URL navigation, and inspect current-session console errors.

## Approved Release Workflow

Preserve the harvested vendor design when saving to Folloze. A platform-required theme identifier does not
mean the page should adopt Folloze branding. Respect the requested tenant, board, and build mode.

Once publication is authorized, carry through save/readback, a descriptive seller-account vanity URL,
publication, anonymous hosted QA, and the configured tracking-sheet entry. Reuse authorization within the
approved scope; do not request the same approval again. For draft-only requests, stop at the draft. Never
invent a tracker destination or claim an unverified write; use the configured tracker or request the missing
location. Update an existing board/URL row where appropriate and read back the final values.

Local QA is insufficient for release. On the anonymous published URL, test the included interactions and viewers,
repeated open/close behavior, images, CTA destinations, desktop, 390px, and 320px. Inspect runtime errors and
fix blocking defects in this page, then repeat the affected checks on the hosted result. Keep source, local
QA, Folloze save/readback, publication, anonymous verification, and tracker readback as separate receipts.
Apply the available environment's required analytics/tracking checks without claiming event delivery from
configuration alone. No external delivery is implied by publication.

## QA Gates

Run the [One-to-One Account Experience Acceptance](references/account-experience-acceptance.md) checklist.

Before final response or publish:

- Account identity is correct and not confused with a similarly named entity.
- `$abm-strategist` handoff is approved or explicitly in repair mode and declares `build_mode: mcp_html`.
- A durable `$brand-harvester` bundle exists in the active project repo, its validation status is `ok`, and all required outputs and evidence statuses were reviewed.
- Rendered desktop and mobile views were compared with the harvested source screenshots or approved equivalent brand evidence.
- Public-facing claims are sourced or user-approved.
- Private context has been translated into public-safe problem language.
- Every visible personalized element has a named source and has passed the Safe/Risky/Prohibited rubric.
- Any Risky personalized element has been generalized, explicitly confirmed by the user, or removed.
- CTA is specific and functional.
- Authentic vendor and account logos appear together in the top header at all three widths, unless the user
  explicitly directed otherwise. Their presentation implies no unsupported endorsement.
- The parent target account remains the primary narrative subject across the hero, navigation, CTA, and page
  arc. Supporting business units have not displaced it.
- The account-substitution test fails as intended: another peer account would require material copy changes.
- Every account fact passes the orphan-fact test and connects to a seller mechanism, buyer outcome, proof, or
  next action. The first two sections pass the value-clarity test.
- The buying situation and one central promise are clear; copy passes the reference's revision tests and the
  CTA asks for a commitment supported by the relationship and evidence.
- The selected interaction, or the reason not to add a tool, passes the Useful Interaction Gate. ROI/performance claims have sourced assumptions
  and a named model owner; illustrative scenarios disclose their arithmetic and make no account-fact claims.
- At least two purposeful visuals beyond logos load correctly and support the sales argument.
- Adjacent editorial and video-cover imagery use distinct source assets unless deliberate repetition has a
  documented communication purpose. Lazy-loaded images have nonzero natural dimensions after being scrolled
  into view.
- The Working Content Gate passes when suitable approved assets exist. Video playback is visibly verified, and
  each resource states a buyer takeaway tied to the account argument.
- URL resources pass the On-Page Resource Viewer checks, including blocked-source fallbacks.
- Hosted resource readers visibly paint their nested content with nonzero child geometry. DOM text alone does
  not count as visual verification.
- Copy follows the persuasive sales chain and contains no internal research agenda.
- Headline punctuation and button styles match the harvested evidence, including the computed style of the
  rendered button label.
- Page composition includes meaningful variety and does not repeat equal-card rows across adjacent sections.
- When sibling pages are in scope, their differences reflect the buying job and content, not only a new logo,
  palette or noun substitution. The strongest media is discoverable, not merely present in the HTML.
- Full-width transition treatment matches the harvested source pattern where applicable.
- Desktop, 390px, and 320px layouts are readable.
- A fresh anonymous navigation reaches the hosted `data-ready` state. Every small finite interaction
  combination is exercised, selection changes invalidate stale results, and form actions do not navigate away.
- Buyer-facing copy, links, interactions, desktop/mobile layout, placeholders, and dead controls have been checked and any blocking issues have been fixed or explicitly reported.
- Present personalized elements and sources before requesting any needed publication approval. Carry forward
  approval already given for the same scope; request renewed approval only for a material scope change.
- If saved through Folloze, report local source path, board ID, returned designer URL, and public URL status separately.

## Final Response

Return the local file path, strategist handoff and repair-mode status, brand-harvest path and requirement
acceptance, account/page angle, chosen interaction or no-tool rationale, CTA, source boundary caveats, desktop/390px/320px QA,
and separate Folloze save, readback, draft, vanity URL, publish, anonymous-verification, and tracker-readback
states. Report any remaining gap explicitly.
