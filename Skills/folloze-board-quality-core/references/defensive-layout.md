# Defensive layout

Build for variable content, narrow containers and failed assets. Apply these checks within the selected HTML, native or hybrid mode. Keep the source brand and accepted journey authoritative. Native controls use supported settings and rendered checks; do not inject CSS or change modes to force a recipe.

## During implementation

| Risk | Preferred response |
| --- | --- |
| Long account, resource or button text | Let important copy wrap and containers grow. Use truncation only for secondary information when the full value remains accessible. |
| Flex or grid content pushes the page wider | Allow the relevant item to shrink with `min-inline-size: 0`; use `minmax(0, 1fr)` for a shrinkable grid track where appropriate. Wrap toolbars and actions when space runs out. |
| Fixed-height hero or fixed-width button clips copy | Use content-driven size, padding and suitable minimum dimensions. Account for persistent headers and short viewports. |
| Large image, video or embedded reader | Bound its inline size and preserve its intended aspect ratio. Crop photography deliberately; contain logos and meaning-bearing screenshots. |
| Hero image or font fails to load | Keep a tested fallback background, readable text, stable layout and useful alternative text. Check the actual fallback font. |
| Hover effect interferes with touch | Restrict hover-only decoration to `@media (hover: hover)`. Keep the action available by touch and keyboard. |
| Modal scroll moves the underlying page | Use appropriate scroll containment and focus handling. Keep close and primary actions reachable in short viewports. |

Do not hide page overflow to conceal an oversized element. Deliberate carousels may scroll within their own region. A crop must preserve essential content, focus rings and controls.

Example for a shrinkable content column, not a global reset:

```css
.account-layout { display: grid; grid-template-columns: minmax(0, 1fr); }
.account-copy { min-inline-size: 0; overflow-wrap: anywhere; }
.account-actions { display: flex; flex-wrap: wrap; gap: 1rem; }
.account-action { min-block-size: 2.75rem; padding: .75rem 1rem; }
.account-media { max-inline-size: 100%; block-size: auto; }
```

## Rendered checks

Use desktop near 1440px, mobile at 390px and the narrowest supported width, normally 320px. Include the actual embed or content-column width. Perform the checks that apply to the changed surface:

- Replace the account name and headline with substantially longer text; try an unbroken URL and a longer CTA. Confirm important words and actions remain readable.
- Check sparse, empty and larger content sets, including missing logos and unequal resource-title lengths.
- Fail the principal image and use the fallback font. Verify text contrast and useful fallback content.
- Inspect keyboard focus, touch access, an open menu or reader, and a short viewport. Check text enlargement or 200 percent zoom without losing content or actions.
- Confirm no unintended page-level horizontal scroll. Inspect the underlying cause rather than adding a clipping rule.
- For animation, test the complete reduced-motion state and the static fallback. Follow the illustration contract when applicable.

Restore the approved content after stress testing. Record viewport/container, tested state, result, screenshot or measurement, current artifact hash and any limitation in the existing QA record. A clean screenshot of the default state does not prove the stress cases. No second approval system is required.

## Sources

Adapted principles, with independently written guidance: Ahmad Shadeed's [Defensive CSS](https://defensivecss.dev/), especially [flex minimum size](https://defensivecss.dev/tip/flexbox-min-content-size/), [grid minimum size](https://defensivecss.dev/tip/grid-min-content-size/), [fixed sizes](https://defensivecss.dev/tip/fixed-sizes/), [long content](https://defensivecss.dev/tip/long-content/), [text over images](https://defensivecss.dev/tip/text-over-image/) and [mobile hover](https://defensivecss.dev/tip/hover-media/). Treat individual techniques as context-dependent choices, not universal CSS resets.
