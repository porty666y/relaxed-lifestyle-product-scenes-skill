---
name: relaxed-lifestyle-product-scenes
description: Use when creating or generating one-at-a-time or multi-scene ecommerce lifestyle images for home products. Trigger for living room, balcony, sunroom, bedroom, kitchen, dining room, home office, entryway, corridor, laundry, bathroom, family room, media room, terrace, close-up, still-life, whole-home campaign, product scale, recurring-model consistency, main-image or A+ copy-safe zones, and warm U.S. residential advertising. Chinese trigger examples include 居家场景图、单张客厅图、卧室图、厨房使用场景、全屋场景、产品比例、模特一致性、主图安全区、A+安全区、暖阳光影、斑驳光影.
---

# Relaxed Lifestyle Product Scenes

Create warm, cinematic U.S.-market residential product scenes with physically credible use, protected product geometry, stable model identity, and controlled visual variety. Approve the visual direction cheaply before producing individual final images.

## Load References

- Read [references/preview-workflow.md](references/preview-workflow.md) for every multi-scene image request.
- Read [references/identity-locks.md](references/identity-locks.md) whenever a product image, model prompt, model reference, or identity consistency matters.
- Read [references/product-scale.md](references/product-scale.md) before placing a product beside people, furniture, or architecture.
- Read [references/style-fingerprint.md](references/style-fingerprint.md) for every scene unless the user explicitly supplies a different visual style.
- Read [references/usage-logic.md](references/usage-logic.md) before selecting product placement, installation, interaction, or gaze.
- Read [references/diversity-system.md](references/diversity-system.md) for six-scene selection and duplicate prevention.
- Read [references/whole-home-scenes.md](references/whole-home-scenes.md) when selecting rooms and life events.
- Read [references/room-prompt-modules.md](references/room-prompt-modules.md) when writing a prompt for a specific household space or viewpoint.
- Read [references/models-actions.md](references/models-actions.md) when staging people or pets.
- Read [references/camera-composition.md](references/camera-composition.md) when selecting shot scale, camera position, lens feel, or copy space.
- Read [references/layout-safe-zones.md](references/layout-safe-zones.md) whenever the image will receive text, logos, feature copy, or later graphic layout.
- Read [references/prompt-library.md](references/prompt-library.md) when writing production prompts and negative prompts.

## Input Hierarchy

Apply inputs in this order:

1. User instructions and corrections.
2. Product white-background master, multi-view images, dimensions, and technical facts.
3. User model prompt and supplied model reference images.
4. User style references.
5. This Skill's defaults.

Never replace a higher-priority input with a lower-priority default.

## Workflow

1. Set generation mode from the request: Single-Scene Default or Campaign Mode.
2. Declare the deliverable type and Safe-Zone Status: Main image, A+, custom, or explicitly not required.
3. Build a product lock record: silhouette, proportions, verified dimensions, materials, color, controls, openings, seams, supports, accessories, correct use, and allowed viewing angles.
4. Pass the product through the Product Scale Gate before placing people, furniture, or architecture.
5. Build a model lock record when people appear. If the user supplies a casting prompt or references, follow them exactly. If recurring people are unspecified, trigger a consistency decision before preview generation.
6. Select only the requested room and concept in Single-Scene mode; use the diversity matrix only in Campaign Mode.
7. Pass each requested concept through the Real-Use Logic, Positive Affect, Bright-Interior, and Copy-Safe Zone Gates.
8. Create one low-cost preview for the requested scene, or one 2×3 board only for an explicitly requested campaign.
9. Revise only the rejected scene or panel. Preserve approved direction.
10. Produce only approved scenes as independent finals.
11. Verify product geometry, real scale, model identity, placement, interaction, expression, lighting, safe-zone clearance, and continuity with earlier approved scenes.

## Single-Scene Default

A **one room request produces one image**. If the user asks for a living room, balcony, bedroom, kitchen, dining room, close-up, or still life, create only that requested scene. **Do not expand** a single-room request into six concepts, a contact sheet, or a whole-home campaign.

### Preview-First Default

- Create one low-cost preview of the requested scene before its high-resolution final unless the user explicitly asks to skip preview.
- Show composition, product position, model action, scale, safe zone, camera, and light clearly enough for approval.
- Revise that one image until approved; do not generate substitute rooms automatically.
- After approval, produce only that scene as an independent final.
- Preserve the approved product, model, style, scale, and safe-zone records so the user can request the next room later.
- Maintain a compact campaign ledger of approved rooms, actions, cameras, and lighting to prevent later repetition without forcing all scenes to be designed at once.

## Campaign Mode

Use a six-concept board **only when the user explicitly requests** six ideas, six scenes, a full-room campaign, a gallery plan, or a 2×3 preview. The first campaign deliverable is **one unnumbered 2×3 preview board**, not six independent final images.

- No in-image numbers, letters, room labels, captions, watermarks, or other text.
- Refer to panels outside the image by position name: top-left, top-center, top-right, bottom-left, bottom-center, bottom-right.
- Revise only the rejected panel unless the requested change affects the entire campaign.
- Promote only approved panels to independent high-resolution production.

If one multi-panel generation cannot maintain separation, generate six low-resolution concepts and assemble them into one contact sheet. Do not jump to six final-resolution images.

## Six-Scene Output

Use **2 stable sales anchors + 4 controlled variations**:

1. Environmental hero.
2. Functional interaction.
3. Relationship or personal ritual.
4. Feature or material detail.
5. Unusual viewpoint.
6. Model-free still life or secondary room.

Adapt roles 3–6 to the product, but retain the hero and correct-use anchor.

## User Casting Priority

The user's model prompt and supplied model references override every casting default. Do not change requested gender, ethnicity, age, number of people, relationship, appearance, wardrobe, or identity combination.

Use an **American casting fallback** only when the user provides no model direction. The fallback may include American men or women who are white, Black, or Latino; young adults, middle-aged adults, seniors, individuals, couples, friends, or families. Allow same-race and mixed-race casting equally. Do not force diversity within one scene and do not default to East Asian casting unless requested.

When a person repeats, preserve face shape, features, hairline, hairstyle, age, skin tone, body proportions, and overall presence. Use at most two coordinated wardrobe sets unless the user requests otherwise.

## Unspecified Model Trigger

If the user has not specified casting and two or more scenes will reuse a person, do not generate random near-matching faces. Before the preview, trigger one consistency choice:

- one fixed recurring model;
- a fixed pair or small recurring cast;
- intentionally different people in different scenes.

If a fixed person or cast is chosen, create or approve an identity anchor first, then use it for every relevant preview position and final image. If no person repeats, different casting may be used intentionally.

## Product Geometry Lock

Treat the supplied white-background product image as the primary geometry authority; use supplied front, side, rear, and three-quarter views to expand angle coverage.

- Do not redraw the product from text.
- Preserve silhouette, width-height-depth ratios, controls, screens, ports, vents, openings, seams, feet, wheels, stands, brackets, materials, color, texture, logo, and accessory count.
- With one front view, keep the product near the supported front angle. Do not invent unseen sides or rear structure.
- With multi-view references, allow only angles supported by those views.
- Prefer generating the environment and people around reserved product space, then place or composite the protected product and add contact shadow, environmental reflection, and edge integration.
- Do not let relighting, blending, hand correction, or perspective adjustment change product geometry.

## Product Scale Gate

Do not treat a white-background image as physical-size evidence. Before any scene that compares the product with people, furniture, counters, doors, beds, or architecture, build a scale record from real `width x depth x height` dimensions.

- Prefer user-provided or official dimensions in millimeters, including adjustable states, installed height, screen diagonal, and relevant accessories.
- Translate measurements into a visual body landmark or furniture relationship, such as knee height, 42% of the locked model's height, or level with a sofa arm.
- For scale-check previews, keep the model and product on the same depth plane or explicitly control their camera distances.
- Reserve a dimensioned product volume before generating the room and people; do not resize the protected product merely to improve composition.
- If essential dimensions are missing, request them before a human or furniture-context preview.
- Proceed with an approximation only after the user authorizes a stated assumption, and do not promote it to final until approved.
- Report **Scale status** as `verified`, `user-approved approximation`, or `blocked`.

Load complete scale-record, perspective, visual-anchor, and QA rules from `product-scale.md`.

## Real-Use Logic Gate

Before accepting any concept, verify:

- the room matches the product's purpose;
- scale matches people, furniture, and architecture;
- installation height, orientation, support, load, and clearance are plausible;
- gaze, hand contact, and action order match real use;
- power, cables, ventilation, heat, water, maintenance, and access are credible;
- the product does not block doors, drawers, stairs, walkways, seating, or furniture operation;
- children and pets are kept away from unsafe controls, heat, unstable loads, and cables;
- the selling point appears through correct use rather than artificial placement.

Load category rules from `usage-logic.md`. If essential dimensions or installation facts are missing and guessing could make the scene wrong, flag the assumption or request the missing specification before final production.

## Positive Affect Gate

When people use or benefit from the product, communicate **genuine enjoyment**, ease, comfort, satisfaction, or shared pleasure. The emotional cue should help viewers imagine a better everyday experience without turning the scene into a forced advertisement.

- Match intensity to the event: quiet contentment for rest or wellness, relaxed confidence for adjustment or setup, and warmer visible enjoyment for family, couple, friend, food, or entertainment moments.
- Use soft eye-smiles, a relaxed jaw, a slight natural smile, emerging laughter, warm eye contact, or an absorbed look of comfort.
- Support the expression with lowered shoulders, natural breathing, loose hands, open posture, asymmetric weight, and movement captured before or after the peak action.
- Make a readable positive cue present in most human-use scenes, but do not require every person to grin or look at the camera.
- Reject blank faces, tense mouths, stiff shoulders, frozen concentration, mannequin stillness, exaggerated laughter, and identical campaign smiles across the cast.

## Lighting Intent Gate

Lighting must have a credible source, emotional purpose, and commercial function. This gate does not require direct sunlight on the product.

Choose one strategy:

- **Natural-light guidance:** window, sheer, blind, glass-block, branch, or foliage light may touch the product directly or create a brighter path, shadow boundary, or patterned field around it.
- **Interior-light emphasis:** a credible floor lamp, table lamp, wall light, ceiling light, practical fixture, or reflected room light may provide soft side light, rim light, a local pool of light, or background separation.

The product must remain readable through one or more of: controlled luminance difference, edge separation, color-temperature contrast, material highlight, background contrast, or a nearby light field. It need not be the brightest object.

Match light to material:

- glossy plastic or metal: controlled narrow highlight without blown glare;
- matte surfaces: broad soft gradient showing volume;
- black products: rim light or a lighter background;
- white products: slightly darker background and soft side shadow;
- transparent or translucent parts: backlight or side-backlight;
- wood and textile: low grazing light revealing texture.

Reject random unmotivated light spots, flat whole-room illumination, physically conflicting sources, material blowout, and products that disappear into the background.

## Bright-Interior Gate

Default to a bright, airy residential commercial exposure while retaining purposeful direction and dimensional shadow.

- Expose faces, skin tones, hands, and product controls clearly.
- Keep shadow regions readable enough to show wall color, wood grain, textile texture, furniture edges, plants, and room depth.
- Use believable window bounce, ceiling bounce, pale-wall reflection, adjacent-room spill, or soft practical fill to lift deep areas without flattening the directional key light.
- Preserve warm highlights, open midtones, controlled contrast, and visible light-shadow patterns.
- Require **no crushed blacks**, no black empty corners, no blocked-up foliage, and **no heavy vignette** around the frame.
- Keep low-key dusk, dark botanical interiors, and dramatic evening contrast as opt-in variations only when the user requests them.
- The product need not be the brightest object, but it must remain cleanly separated and immediately readable.

## Diversity Gate

Apply this gate in Campaign Mode or across the accumulated campaign ledger, not as a reason to generate six images from one room request.

Across the six concepts require:

- at least three functional zones;
- at least four shot scales;
- at least three camera positions;
- at least three lighting states;
- at least one model-free scene;
- at least one environmental wide and one close detail;
- at least one non-eye-level camera position;
- at least two scenes not organized around a sofa.

Do not repeat the same room + primary action + camera position combination. Do not use reading, coffee, sitting, or smiling beside the product as universal defaults.

## Copy-Safe Zone Gate

When later layout will add text or graphics, lock an exact pixel rectangle before composing the scene and keep all products, people, pets, accessories, feature details, and high-contrast distractions outside it and its guard band.

Before every preview and final, state **Safe-Zone Status** as `Main image`, `A+`, `custom`, or `not required`; never silently omit it. If the request does not specify the asset type, default the preview to the Main-image preset. Use `not required` only when the user explicitly requests a full-bleed image without later text layout.

- Main-image default: reserve the **top 330 px** across the full canvas width, plus at least 40 px clearance below it.
- A+ default: reserve a **649 x 178 px** rectangle at the top-left origin, plus at least 24 px clearance around it where space permits.
- Let a quiet wall, curtain, soft window glow, ceiling, or restrained tonal field continue naturally through the zone.
- Do not generate text, logos, colored overlays, borders, measurements, or guide marks inside the scene.
- Use a temporary mask only for verification; deliver the clean scene with **no visible guides**.
- If the user supplies different coordinates, dimensions, or anchor placement, use those exact values instead of the defaults.

Load full coordinate, scaling, collision, and QA rules from `layout-safe-zones.md`.

## Prompt Output

Before image generation, return:

- one shared style direction;
- product lock summary and supported angles;
- product dimensions, visual scale anchor, and Scale status;
- model lock summary or casting fallback status;
- real-use assumptions and restrictions;
- Safe-Zone Status, canvas size, preset, exact coordinates, guard band, and intended quiet background;
- one requested-scene record and one complete single-scene preview prompt in Single-Scene mode;
- a compact six-position matrix and one 2×3 preview-board prompt only in Campaign Mode;
- one shared negative prompt.

After preview approval, return or execute only the prompt for the approved scene or approved campaign panels.

## Final Check

Confirm that human-use scenes show a natural positive response to the product and that bright interiors preserve readable shadow detail without crushed corners or heavy darkening.

Confirm the campaign feels related through calibrated materials, color, sunlight, product accuracy, and stable casting—not through repeating the same room or pose. Every product must be usable where placed, every installation must be credible, and every recurring person must remain the same identity.
