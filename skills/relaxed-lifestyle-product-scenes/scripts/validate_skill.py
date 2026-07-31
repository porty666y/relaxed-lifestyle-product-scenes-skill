from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
REFERENCES = {
    "whole-home-scenes.md": ["Living room", "Balcony", "Bedroom", "Kitchen", "Dining room"],
    "room-prompt-modules.md": ["Living room", "Balcony and sunroom", "Bedroom", "Kitchen", "Dining room", "Home office", "Entryway and corridor", "Laundry and utility", "Bathroom", "Children and family room", "Stair landing", "Media room", "Patio and covered terrace", "Model-free still life"],
    "camera-composition.md": ["Environmental wide", "Close-up", "Overhead", "High angle"],
    "models-actions.md": ["Model-free", "Senior", "Parent-child", "Pet", "Positive Affect Gate", "genuine enjoyment", "relaxed jaw"],
    "diversity-system.md": ["Six-scene", "Air purifier", "Mobile side table", "Kitchen appliance"],
    "preview-workflow.md": ["Single-Scene Workflow", "one room", "2×3 Preview Board", "position name", "single panel", "approved panels", "No in-image numbers"],
    "identity-locks.md": ["User Casting Priority", "American casting fallback", "same-race", "Product Geometry Lock", "Unspecified Model Trigger", "width x depth x height", "cannot establish physical size"],
    "style-fingerprint.md": ["Warm-Sun Modernism", "walnut", "cognac", "olive", "Color Ratios", "Lighting Intent Gate", "Material-Aware Light", "Bright-Interior Gate", "no crushed blacks", "no heavy vignette"],
    "prompt-library.md": ["Positive Affect Module", "Bright-Interior Module", "Product Scale Module", "Safe-Zone Status", "genuine enjoyment", "no crushed blacks", "no heavy vignette"],
    "layout-safe-zones.md": ["Copy-Safe Zone Gate", "330 px", "649 x 178 px", "top-left origin", "guard band", "no visible guides", "Safe-Zone Status"],
    "product-scale.md": ["Product Scale Gate", "width x depth x height", "body landmark", "same depth plane", "Scale status", "Do not estimate physical size from a white-background image alone"],
    "usage-logic.md": ["Real-Use Logic Gate", "Television", "viewing distance", "ventilation clearance"],
}


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


if not SKILL.exists():
    fail("SKILL.md is missing")

skill_text = SKILL.read_text(encoding="utf-8")
frontmatter = re.match(r"^---\s*\n(.*?)\n---", skill_text, re.DOTALL)
if not frontmatter:
    fail("SKILL.md frontmatter is invalid")

description = re.search(r"^description:\s*(.+)$", frontmatter.group(1), re.MULTILINE)
if not description or not description.group(1).strip().startswith("Use when"):
    fail("frontmatter description must start with 'Use when'")

required_skill_phrases = [
    "Preview-First Default",
    "Single-Scene Default",
    "one room request produces one image",
    "Do not expand",
    "Campaign Mode",
    "only when the user explicitly requests",
    "one unnumbered 2×3 preview board",
    "No in-image numbers",
    "Revise only the rejected panel",
    "Unspecified Model Trigger",
    "Lighting Intent Gate",
    "does not require direct sunlight",
    "Positive Affect Gate",
    "genuine enjoyment",
    "Bright-Interior Gate",
    "no crushed blacks",
    "no heavy vignette",
    "Copy-Safe Zone Gate",
    "top 330 px",
    "649 x 178 px",
    "no visible guides",
    "Safe-Zone Status",
    "never silently omit",
    "Product Scale Gate",
    "width x depth x height",
    "Scale status",
    "User Casting Priority",
    "American casting fallback",
    "same-race and mixed-race",
    "Product Geometry Lock",
    "Do not redraw the product from text",
    "Real-Use Logic Gate",
    "2 stable sales anchors + 4 controlled variations",
    "Six-Scene Output",
    "Diversity Gate",
    "at least three functional zones",
    "at least four shot scales",
    "at least three camera positions",
    "at least three lighting states",
    "at least one model-free scene",
    "Do not repeat the same room + primary action + camera position combination",
    "居家场景图",
    "单张客厅图",
    "主图安全区",
    "A+安全区",
]
for phrase in required_skill_phrases:
    if phrase not in skill_text:
        fail(f"SKILL.md missing required contract: {phrase}")

for filename, required_terms in REFERENCES.items():
    path = ROOT / "references" / filename
    if not path.exists():
        fail(f"required reference missing: {filename}")
    if f"references/{filename}" not in skill_text:
        fail(f"SKILL.md does not link to {filename}")
    text = path.read_text(encoding="utf-8")
    for term in required_terms:
        if term.casefold() not in text.casefold():
            fail(f"{filename} missing required coverage: {term}")
    if re.search(r"\b(?:TODO|TBD)\b", text, re.IGNORECASE):
        fail(f"{filename} contains placeholder markers")

for md_path in ROOT.rglob("*.md"):
    text = md_path.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+\.md)\)", text):
        resolved = (md_path.parent / target).resolve()
        if not resolved.exists():
            fail(f"broken Markdown reference in {md_path.name}: {target}")

print("PASS: relaxed-lifestyle-product-scenes content contract satisfied")
