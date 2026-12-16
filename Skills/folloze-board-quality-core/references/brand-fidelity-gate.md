# Brand Fidelity Gate

Use this gate before visual design and again during rendered QA. It prevents a page from being technically on-palette while still feeling unlike the source brand.

## 1. Identify the source systems

Decide which visual system owns each part of the experience:

- corporate;
- product or sub-brand;
- campaign or event;
- approved co-brand or supporting account brand;
- Folloze-owned.

When a product, sub-brand, campaign, or event site is visibly different from the corporate site, inspect and capture that exact source. Do not use a corporate homepage as a universal proxy. For co-branded work, name the primary and supporting systems and keep their palettes, typography, logos, voice, proof, and control treatments separate unless the source explicitly shows inheritance.

## 2. Capture component families

Do not stop at logo, colors, and fonts. Capture the primary action and every control family the approved composition will use, such as:

- secondary action or text link;
- header or navigation action;
- light-on-dark or dark-section action;
- resource/content action;
- form action.

For each family, record the source page and label or locator plus:

- button, link, or native-control role;
- fixed, minimum, or content-driven height;
- padding and border radius;
- font family, size, weight, letter spacing, and text transform;
- foreground, background, border, and icon treatment.

One attractive source button is not permission to apply that treatment to every control.

## 3. Assign surfaces before styling

Create a short surface map before CSS or native styling:

```text
Brand fidelity map:
- Source systems:
- Primary system:
- Supporting systems and explicit inheritance:
- Surface -> source system:
- Surface -> allowed component families:
- Excluded or unavailable signals:
```

Every surface has one source-system owner. Every control on that surface uses a component family measured from that system. Split mixed-brand regions into separately owned surfaces or use a source-supported lockup; never average two systems into a generic theme.

## 4. Verify the rendered result

Render at least one desktop viewport near `1440 x 900` and one mobile viewport no wider than `414` px. For every used component family:

- compare the source and rendered screenshots side by side;
- capture computed styles for HTML or structured readback for native controls;
- check font family, size, weight, foreground, background, radius, height or minimum height, and label wrapping;
- record the semantic locator, viewport, result, and mismatches;
- bind the report to the current artifact or configuration hash.

Screenshot comparison supports judgment but does not replace computed or structured evidence. Re-run the matrix after any typography, token, spacing, label, selector, or responsive change.

## Responsive repair order

If a source-faithful label does not fit the measured control:

1. use the source's shorter label or compact family;
2. use a documented minimum-height policy when wrapping is legitimate;
3. use a separately evidenced mobile family;
4. report the exception for visual approval.

Do not silently widen every button or replace the brand family with a generic responsive treatment.

## Pass criteria

The gate passes only when source systems and surface ownership are explicit, every used control family has source evidence, desktop/mobile computed or structured checks pass, source screenshots were compared, and no unexplained cross-system blending remains.

This gate proves local brand fidelity only. It does not prove or authorize Folloze save, theme binding, publication, vanity, anonymous access, analytics delivery, tracker updates, commits, or pushes.
