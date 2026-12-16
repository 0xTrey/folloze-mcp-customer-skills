# Source-derived component recipes

Measure each source system once per material design revision and reuse its recorded values across the pack. Corporate, product, event and target-account systems remain separate. A recipe is a measured input plus an HTML/native mapping and verification result, not a universal CSS preset.

| Recipe | Capture | Map and verify |
| --- | --- | --- |
| Header | Logo bounds, spacing, background, nav and action styles | Check both brands where required; inspect mobile menu and actual logo size |
| Primary/secondary actions | Rendered label font, weight, height, padding, radius, colors and states | Map into scoped CSS or supported native theme tokens; measure the actual button after save |
| Dark surface | Foreground, contrast, secondary border, focus state | Verify on its own surface; do not reuse light-surface values blindly |
| Typography | Loaded family, fallback, size, weight, line height, title punctuation | Verify which font actually loaded; a declared unavailable font is a fallback, not a licensed embed |
| Content card/leading asset | Crop, image ratio, title hierarchy, resource label, action | Check loaded image dimensions, native item binding and reader |
| Form/menu | Label, help, error, selected and focus treatments | Check narrow widths, keyboard, real submission state and reachable actions |

Store source URL/locator, source capture, artifact hash, desktop/mobile measurements, source values, implemented values and any justified adaptation. Touch-target enlargement can be a documented accessibility adaptation; it is not evidence that the source used that height. Native controls may impose a fixed height despite padding. Inspect computed geometry before changing unrelated styles.

## Logo recipe

1. Confirm the official asset and organization. Keep vendor, target recognition and actual proof-customer roles distinct.
2. Inspect viewBox/intrinsic whitespace and visible mark bounds. Preserve the mark and aspect ratio; adjust the surrounding frame or source crop only when permitted.
3. Set visual size and clear space on the actual background. Do not equate equal file widths with equal visual weight.
4. Verify loaded dimensions, crispness, contrast, alt text, desktop and phone presentation. Keep customer marks on a suitable surface.
5. If dynamic account-logo recognition produces a placeholder, retain a complete vendor-only fallback. Use approved exact-domain logo mappings when supported. Never infer industry from the logo rule.

Prefer the source's shorter action label or measured mobile treatment when text does not fit. Keep styles scoped to the board or component. No global body overrides, fixed negative host offsets, fabricated product UI, eyebrow-headline-dek stacks or zero-padded visual sequences.

For a requested, source-grounded illustrative asset, follow [product illustrations](product-illustrations.md). The prohibition on fabricated product capabilities and misleading interface depictions remains in force. Apply [defensive layout](defensive-layout.md) to real page controls and content, including the illustration's host.
