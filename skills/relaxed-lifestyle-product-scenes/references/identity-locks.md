# Identity and Product Locks

## User Casting Priority

The user's casting prompt and supplied people references always win. Preserve requested gender, ethnicity, age, relationship, count, wardrobe, and appearance. Do not “improve diversity” by replacing the requested cast.

## American casting fallback

Trigger only when no model direction exists. Select for the product audience from:

- American men or women;
- white, Black, or Latino models;
- young adults, middle-aged adults, or seniors;
- individuals, couples, friends, parents, and families.

Allow same-race couples and families, mixed-race couples and families, or single-person scenes. Diversity is an available casting range, not a compulsory pairing rule. Do not default to East Asian or Chinese casting unless requested.

If casting materially changes the campaign, offer a small casting sheet or a concise recommendation before final production.

## Unspecified Model Trigger

When no casting prompt or model reference is provided, check whether any person will recur across two or more preview positions.

- If yes, pause before preview generation and choose: one fixed model, a fixed pair/small cast, or intentionally varied casting.
- If a fixed model or cast is selected, create or approve a front, three-quarter, profile, and optional full-body identity anchor.
- Use the same anchor in every position where that person appears.
- If varied casting is selected, differences are intentional and must be recorded in the scene matrix.

Do not treat six similar-looking but nonidentical faces as consistent casting.

## Model Identity Record

When a model is fixed, record:

- model ID;
- face shape and facial proportions;
- eye spacing, nose shape, lips, jaw, and distinctive features;
- hairline, hair color, texture, length, and hairstyle;
- age range and skin tone;
- height impression, shoulder width, torso and limb proportions;
- body type, posture, makeup level, and grooming;
- approved wardrobe sets and accessories.

Use a supplied front, three-quarter, profile, and optional full-body reference when available. If none exists, generate a neutral casting sheet first and obtain approval.

Expressions, camera angles, and actions may change. Identity features may not.

## Wardrobe Continuity

- Use one outfit for directly connected moments.
- Use at most two coordinated outfits across a six-scene campaign by default.
- Prefer linen, cotton, fine knit, soft wool, or restrained activewear.
- Use ivory, oatmeal, camel, clay, olive, muted blue, chocolate, warm gray, charcoal, or soft black.
- Separate skin and clothing from similarly colored walls and furniture.
- Avoid visible logos, busy patterns, formal business wear, and influencer styling unless requested.

## Product Geometry Lock

Create a product record from the supplied images:

- master white-background view;
- front, left, right, rear, top, and three-quarter views when available;
- verified real `width x depth x height`, dimension source, adjustable states, installed height, and weight;
- silhouette and width-height-depth ratio;
- controls, display, ports, openings, grilles, seams, hinges, fasteners, feet, wheels, brackets, stands, cables, and accessories;
- material, finish, exact color, gloss level, texture, and logo placement.

The product reference is not style inspiration; it is geometry evidence.

A white-background image cannot establish physical size by itself. Pair the geometry evidence with at least one known real measurement and load `product-scale.md` before staging it beside a person or furniture.

## Angle Coverage

- One front image: front or very mild three-quarter only; avoid exposing unknown side depth.
- Front and side images: front, side, and supported shallow three-quarter angles.
- Full multi-view set: use angles that can be reconstructed from evidence, while preserving every visible feature.
- Never invent a back, hidden control, cable path, vent, or support.

## Protected Compositing

Prefer this sequence:

1. Plan scale, floor contact, clearance, and camera perspective.
2. Generate room and people with reserved product volume.
3. Place the matching product view or protected cutout.
4. Apply only necessary perspective correction within supported angle coverage.
5. Add contact shadow, bounce light, environmental reflection, occlusion, and depth integration on separate masks or layers.
6. Correct hands around the product without repainting protected product details.

Do not alter the product silhouette to fit the scene. Change the scene or camera instead.

## Final Identity Checks

- Compare recurring faces against the same reference sheet.
- Compare the product against the master at matching visible regions.
- Reject changed buttons, displays, vents, seams, supports, logos, color, or scale.
- Reject product-to-person or product-to-furniture scale that conflicts with the verified dimension record.
- Reject a person whose ethnicity, age, hair, face, or body has drifted from the lock record.
