# Preview Workflow

## Single-Scene Workflow

Use this as the default. A request for **one room** or one shot produces one low-cost preview image, not a six-panel board.

1. Lock the requested room, action, product angle, scale, model, safe zone, camera, and lighting.
2. Generate one preview image at reduced production cost.
3. Accept feedback on that image and revise only it.
4. Promote it to one high-resolution final after approval.
5. Save its approved decisions in the campaign ledger.
6. When the user later requests another room, reuse the product and identity locks while choosing a sufficiently different action, camera, and light.

Do not propose or generate five additional rooms unless the user explicitly asks for multiple concepts or a campaign.

## 2×3 Preview Board

Use one unnumbered 2×3 Preview Board only as the first visual approval artifact for explicitly requested six-scene campaigns. The board validates art direction before individual final production.

Each panel must communicate:

- room or functional zone;
- model or model-free state;
- primary action;
- product size and location;
- shot scale and camera position;
- dominant light and palette.
- intended text-safe negative space when later layout is required.

Do not spend preview effort on microscopic product text, perfect hand edges, final reflections, or print-level resolution.

## No in-image numbers

Do not place numbers, letters, room names, captions, watermarks, or feedback labels inside the six images. Identify panels externally by position name:

- top-left;
- top-center;
- top-right;
- bottom-left;
- bottom-center;
- bottom-right.

If production software requires internal IDs, keep them in metadata, filenames, or a temporary margin that is excluded from the delivered preview.

## Preferred Mixed Method

1. Generate or design six scene concepts in one coherent board.
2. Reserve a product volume with correct scale and orientation in every panel.
3. Use the real product cutout or a protected proxy when the tool supports compositing.
4. Use the locked model reference when a recurring model appears.
5. Apply one shared color direction while keeping room, camera, and action varied.
6. Preserve each panel's safe-zone proportions and keep subjects outside the corresponding guard band.

If a single board generation causes panel bleeding, repeated rooms, or unreadable products, generate six low-resolution concepts and assemble them into one contact sheet. This fallback still counts as one review artifact, not six finals.

## Feedback by Position Name

Accept concise feedback:

- `Keep top-left, top-right, and bottom-right.`
- `Replace top-center with a bedroom high angle.`
- `Keep bottom-left composition but change the action.`
- `Remove the child from bottom-center.`
- `Use the top-left model in top-center and bottom-left.`

Revise only the rejected panel. When one direction fails, revise a single panel rather than rebuilding the board. Do not regenerate approved panels unless a global change—product color, model identity, campaign palette, or aspect ratio—requires it.

## Promote Approved Panels

For approved panels:

1. Restate the approved room, camera, action, light, model ID, and product angle.
2. Produce the final at the requested aspect ratio and resolution.
3. Use the same product master and model identity references.
4. Correct product integration, hands, contact shadows, reflections, and local depth.
5. Compare the final against the approved panel rather than redesigning it.
6. Verify exact safe-zone coordinates with a temporary overlay, then remove every guide before delivery.

## Cost-Control Rules

- Default to one requested scene at a time.
- Do not convert a living-room, bedroom, kitchen, balcony, dining-room, close-up, or still-life request into a six-image job.
- Do not produce six final images before preview approval unless explicitly requested.
- If only one panel fails, replace one panel.
- If the user approves three panels, produce three finals—not six.
- Reuse approved campaign decisions, product locks, and model locks across revisions.
- Keep all panel names, safe-zone coordinates, and feedback notes outside the preview image in the response or production metadata.

## Preview Prompt Skeleton

### Single scene

Create one art-direction preview for the requested `[room and commercial role]`. Use the locked product at verified real scale, the locked model if applicable, the declared safe-zone preset, correct real-use placement, `[action]`, `[camera]`, and `[motivated light]`. Preserve enough detail to judge the decision while avoiding final-resolution micro-retouching. Generate one image only, with no in-image labels or guides.

### Campaign board

Create one coherent 2×3 storyboard contact sheet with six clearly separated images and no in-image text. Each position shows a different approved commercial role, room, action, shot scale, camera position, and lighting state while maintaining the same calibrated visual world. Use the supplied product reference as a protected visual asset and the supplied model reference whenever that person appears. Treat the board as an art-direction preview, not final retouching. No panel bleeding, no duplicated room, no changed product geometry, no changed recurring face, no numbers, no letters, no labels.
