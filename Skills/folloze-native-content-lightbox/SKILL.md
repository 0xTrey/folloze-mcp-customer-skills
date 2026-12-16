---
name: folloze-native-content-lightbox
description: Connect resource cards in a Folloze HTML section to the native Lightbox for verified same-board content. Use when a visitor should read, close and return to a card or retain an interaction while reading. Includes a same-tab launcher and return checks.
---

# Folloze Native Content Lightbox

Use the board's own item viewer for approved content. Preserve normal navigation, explicit downloads and contact actions.

## Match the destination

1. Read the exact board and its Content items in the authorized workspace. Match by source and title, record item ID, status and audience, then copy the visitor item URL. A source article URL, Content Center ID or Designer URL alone cannot open the correct reader.
2. Verify that the board viewer is Lightbox and that the item opens in the same tab. Preserve email verification and other controls. If a change is required, apply it only within the user's authority. Do not alter the gate to make a test pass.
3. Reuse matching items. For a missing item, check the connected service's documented operations and creation authority. Reconcile any pending or ambiguous result before retrying. Wait for a readable, ready item and its actual board URL before wiring it. Without that, omit the action from the release candidate or report the missing binding. Never invent an item path.

## Connect the card

Use [the scoped example](assets/item.fragment.html) for HTTPS boards whose copied item URL is the board path followed by a single `/items/<slug>` route. Replace both example addresses, accessible label and visible text. Preserve the data attributes if restyling. Combine all cards in one wrapper with one script. When adapting to a page with its own root, give that root the board attribute and scope the script to it. Other route shapes require fresh platform evidence.

The button hands control to the host through same-tab navigation. The example restores the triggering control and scroll position in the same tab after the host returns, including after reload. It stores only an index, offset and time. If a page has independent state, preserve approved non-sensitive choices separately and test them. Keep secrets, visitor identifiers and form values out of markup, storage and events. Use the current analytics guide for additional events. A click alone establishes intent.

## Verify in the host

Check the current HTML section guide and apply the [content item contract](../folloze-board-quality-core/references/content-item-experience-contract.md) if installed. If working from a standalone copy, verify the approved source, framing restrictions and any fallback directly. Save or publish only as requested. Recheck exact board identity and current revision immediately before each write. Verify saved and published results separately.

- Open every card well down the page on desktop and phone. Verify the correct article body, same tab and native controls. Close with keyboard and touch, check scroll position, focus and prior selections, then reopen a different card.
- Test direct item links in a fresh session for the intended access policy. Check failure states without exposing gated content.
- A local example cannot prove host behavior. Report blocked rendering, unwanted new tabs or lost state. Use an approved inline summary only when the user accepts that alternative.

The portable example needs no Content API key or access to a developer repository.
