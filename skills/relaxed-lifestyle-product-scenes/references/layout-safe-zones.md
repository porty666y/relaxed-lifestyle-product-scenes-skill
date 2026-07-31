# Layout Safe Zones

## Copy-Safe Zone Gate

Reserve an exact post-layout text region before placing the product, people, camera, furniture, or light emphasis. Treat the safe zone as a hard collision boundary, not a vague request for copy space.

Use a top-left origin for all pixel coordinates:

- `x` increases to the right;
- `y` increases downward;
- record `canvas width x canvas height`;
- record safe-zone `x, y, width, height` in final-output pixels.

## Default Presets

Apply the preset that matches the intended asset. Do not reserve both presets in one image unless the user explicitly asks for both. For a mixed campaign, record the preset separately for every approved panel. If the asset type is unknown, resolve Main image, A+, or custom before final production.

Always declare **Safe-Zone Status** before generation. If the user does not identify an asset type, use the Main-image preset for the preview rather than omitting copy safety. Use `not required` only after the user explicitly requests a full-bleed scene with no later text layout.

### Main-image preset

- Reserve the **top 330 px** across the full final canvas width.
- Coordinates: `x=0, y=0, width=canvas width, height=330 px`.
- Apply to both 2000 x 2000 and 1600 x 2000 examples unless the user gives another canvas or location.
- Keep the main product, every face, body, hand, foot, pet, and important functional detail below the boundary.

### A+ preset

- Reserve a **649 x 178 px** rectangle.
- Default coordinates: `x=0, y=0, width=649 px, height=178 px`.
- Use the reference's top-left placement unless the user specifies another anchor.
- Keep logos, products, people, hands, faces, feature callouts, and focal props outside this rectangle.

## Guard Band

Add a neutral guard band outside the hard safe zone so generative drift, hair, fingers, product edges, or cropping do not touch the future text.

- Main image: use at least 40 px below the 330 px boundary.
- A+: use at least 24 px around the 649 x 178 px rectangle where canvas space permits.
- The guard band may contain low-detail background continuation but no product silhouette, face, limb, pet, high-contrast prop, or strong shadow edge.

The hard safe-zone dimensions remain exact; the guard band is extra clearance outside them.

## Allowed Safe-Zone Content

Use visually quiet background that supports future type:

- plain or softly textured wall;
- calm curtain field;
- restrained window glow without clipped highlights;
- low-detail ceiling or architecture;
- broad, even color or gentle tonal gradient;
- subtle natural shadow with low contrast and no busy pattern.

Do not place text during scene generation. Do not fill the zone with blank white unless that matches the approved scene. Continue the room naturally while reducing detail and contrast.

## Forbidden Intrusions

Reject a scene when any of the following enters the hard safe zone or its required guard band:

- any part of the protected product or accessory;
- face, hair, torso, hand, foot, clothing edge, or pet;
- product-use contact point or feature being sold;
- furniture edge that visually splits the text block;
- dense foliage, shelves, frames, lamps, or patterned decor;
- hard sun patch, window-grid shadow, bright specular highlight, or strong contrast boundary;
- generated words, pseudo-text, logo, caption, guide, border, pink overlay, or measurement label.

## Composition Procedure

1. Lock the final canvas size before generation.
2. Select Main-image, A+, or a user-defined preset.
3. Convert the safe zone into exact pixel coordinates and relative percentages for the generator.
4. Place the product and human action outside the hard zone plus guard band.
5. Direct gaze, furniture lines, and purposeful light from the active image area toward the product, not through the text region.
6. Keep the safe-zone background calm but visually connected to the room.
7. Verify with a temporary overlay or mask during QA.
8. Remove the overlay before delivery: **no visible guides**, colored blocks, dimensions, or safe-area markings in the final image.

## Scaling Rule

Generate at the requested final dimensions whenever possible. If a preview or draft uses another size, preserve the safe zone proportionally:

- relative `x = safe x / final canvas width`;
- relative `y = safe y / final canvas height`;
- relative `width = safe width / final canvas width`;
- relative `height = safe height / final canvas height`.

Recheck the exact pixel rectangle after resizing or cropping. Do not assume that proportional scaling survives a changed aspect ratio or crop.

## Output Record

For every scene intended for later text layout, report:

- canvas size;
- preset name;
- exact safe-zone coordinates;
- guard-band size;
- intended background inside the zone;
- subject placement outside the zone;
- whether final QA found any intrusion.
