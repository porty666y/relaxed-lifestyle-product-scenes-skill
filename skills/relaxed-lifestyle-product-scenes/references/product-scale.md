# Product Scale

## Product Scale Gate

Lock real-world scale before placing a product beside people, furniture, counters, doors, beds, or architecture. Product reference images preserve appearance and proportions, but **do not estimate physical size from a white-background image alone** because canvas padding and isolated presentation provide no reliable measurement.

## Required Scale Inputs

Prefer official product dimensions in millimeters:

- `width x depth x height`;
- installed height or mounting range;
- minimum and maximum size for adjustable or extendable products;
- diameter for circular products;
- screen diagonal when relevant;
- accessory dimensions when accessories affect use;
- weight when support or stability matters.

Three-view images improve depth and angle accuracy but do not replace at least one known real measurement. If only one measurement is available, use visible image proportions to derive supported dimensions and keep unknown depth angles restricted.

## Missing-Dimension Rule

- For a human-interaction or furniture-context preview, require all dimensions that affect the visible scale and use logic.
- If dimensions are missing, request `width x depth x height` before generation rather than silently guessing.
- If the user authorizes approximation, mark the scale as provisional and state the assumed measurement before generating.
- Do not promote a provisional-scale scene to final production until the user supplies or approves the real size.
- A category average is a fallback only with explicit user approval; never present it as the product's verified size.

## Product Scale Record

Record:

- verified or provisional `width x depth x height`;
- source of dimensions: user, specification sheet, packaging, or approved assumption;
- supported product views;
- installed, folded, raised, lowered, opened, or operating state;
- floor, wall, furniture, or hand contact plane;
- model height assumption when a person is used;
- product-to-person and product-to-furniture ratios;
- required clearance around the product.

## Translate Dimensions into Visual Anchors

Prompts should include both measurements and an intuitive comparison. Convert the product height into a believable **body landmark** or furniture relationship:

- ankle, lower calf, knee, mid-thigh, hip, waist, chest, or shoulder height;
- below, level with, or above a sofa seat or arm;
- below, level with, or above a typical counter or tabletop;
- fraction of a door height or cabinet bay;
- exact screen width relative to its console.

Example: `Product height 720 mm; beside the locked 1700 mm adult it reaches slightly above the knee, approximately 42% of body height.`

Do not use only vague words such as small, compact, large, or tall.

## Perspective and Depth Rules

- For scale-check previews, place the model and product on the same depth plane or state their camera distances explicitly.
- Keep the product near the same focal plane as the interacting person or a known furniture anchor.
- Avoid using foreground enlargement or background shrinkage to fake importance.
- Keep the product in the central low-distortion region of the frame.
- Use a credible lens and camera height; avoid ultra-wide perspective for scale-critical comparisons.
- Check floor contact, horizon, verticals, and contact shadows against the same perspective grid.

## Reserved Product Volume

When protected compositing is available:

1. Establish the room scale from architecture and known furniture.
2. Reserve a three-dimensional product volume using verified dimensions.
3. Position people and hands around that volume.
4. Composite the correct product view into the reserved volume.
5. Add contact shadow, occlusion, bounce light, and environmental reflection without resizing the product for aesthetics.

If the product looks too small or too large, change the camera, furniture, or model placement. Do not arbitrarily scale the product away from its real dimensions.

## Scale QA

Report **Scale status** as one of:

- `verified`: official or user-provided dimensions are applied;
- `user-approved approximation`: assumptions are stated and approved;
- `blocked`: essential scale information is missing.

Reject the scene if:

- the product-to-person ratio conflicts with the Product Scale Record;
- a product reaches the wrong body landmark;
- furniture contact or installation no longer fits its real dimensions;
- perspective makes the product visibly inconsistent with nearby anchors;
- the scale changes between preview panels or approved finals.
