# Content Item Experience Contract

## Scope

Apply this contract to every buyer-facing article, PDF, report, deck, video, recording, case study, guide, or equivalent resource added to an experience. It does not apply to normal navigation, contact, demo, or footer links.

Use only public, approved, or user-provided material. Preserve source rights, gating, and attribution requirements; do not expose private workspaces, account data, or internal operating details.

## Primary Access Rule

The primary experience must keep each in-scope content item on-board: render it natively or embed it directly. When a direct embed is not the right presentation, open it in an accessible in-page iframe reader. An external or new-tab destination is a fallback only, never the only planned primary experience.

Before opening a reader, precheck that the source can be framed, including `X-Frame-Options` and applicable Content Security Policy frame restrictions. Never open a blank iframe. If live framing is blocked or unsafe, keep the reader path by loading a source-grounded `iframe.srcdoc` briefing that identifies the item and its key approved takeaways, or render that briefing directly on the board as the native/embedded primary item. An inline-only reader panel is not the iframe-reader mode. Expose the original source as the safe external fallback.

## Accessible Reader Requirements

- Give the reader a labeled dialog or drawer and a descriptive iframe `title`.
- The launching control identifies what opens and uses `aria-haspopup="dialog"` and `aria-controls` for the reader container.
- Support an obvious close control, `Escape`, and focus restoration to the launching control after close.
- Provide a visible source fallback that opens with `target="_blank"` and `rel="noopener"`; label it as an external fallback rather than the primary action.
- Track reader open, source/fallback activation, and close with distinct analytics events on the controls that perform those actions when analytics are supported.
- Verify the native/embedded/reader state and fallback at desktop and mobile widths. A failed frame, inaccessible dialog, or missing fallback blocks save/publish readiness.

## Safe Inline Briefing And Parser Safety

An inline briefing or `srcdoc` fallback must be grounded in the approved source and clearly distinguish summary from the original item. It must not fabricate details or silently substitute unrelated material.

When source text is placed in inline JavaScript, JSON, or an iframe `srcdoc`, preserve Folloze parser safety. The outer custom script must not contain literal `</script>`, `</body>`, or `</html>` tokens; split or omit closing tags before interpolation. It also must not contain literal or Unicode-escaped HTML entity tokens such as `&amp;`, `&quot;`, `\u0026amp;`, or `\u0026quot;`: Folloze can materialize and entity-decode them before JavaScript execution. Assemble the ampersand at runtime (for example, `String.fromCharCode(38) + "quot;"`) or use text-safe DOM assignment, and never concatenate untrusted text into executable markup.

After Folloze save, compile or otherwise validate the hosted injected script and exercise the reader on the public experience URL. Local parsing alone is not sufficient evidence for parser-sensitive `srcdoc` builders.
