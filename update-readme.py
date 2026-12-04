#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CREDITS_FILE = ROOT / "credits.json"
README_FILE = ROOT / "README.md"
EXTS = {".png", ".jpg", ".jpeg", ".webp"}

images = sorted(
    [p.name for p in ROOT.iterdir() if p.is_file() and p.suffix.lower() in EXTS]
)

if CREDITS_FILE.exists():
    credits_data = json.loads(CREDITS_FILE.read_text(encoding="utf-8"))
else:
    credits_data = {}

# Keep existing entries and register any new wallpaper files
updated = {}
for img in images:
    entry = credits_data.get(img, {})
    default_title = Path(img).stem.replace("_", " ").replace("-", " ").title()
    updated[img] = {
        "title": entry.get("title", default_title),
        "author": entry.get("author", "Unknown"),
        "source": entry.get("source", ""),
        "notes": entry.get("notes", ""),
    }

CREDITS_FILE.write_text(
    json.dumps(updated, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
)

lines = [
    "# Neo-Brutalism Wallpapers",
    "",
    "Wallpaper collection for [neo-brutalism-desktop](https://github.com/NobelC/neo-brutalism-desktop).",
    "",
    f"Total wallpapers: **{len(images)}**",
    "",
    "## Gallery & Credits",
]

for img in images:
    meta = updated[img]
    lines.append("")
    lines.append(f"### {meta['title']}")
    lines.append(f"- **File:** `{img}`")
    lines.append(f"- **Author / Credit:** {meta['author']}")
    if meta["source"]:
        lines.append(f"- **Source:** {meta['source']}")
    else:
        lines.append("- **Source:** _Add link or source in `credits.json`_")
    if meta["notes"]:
        lines.append(f"- **Notes:** {meta['notes']}")
    lines.append("")
    lines.append(f"![{meta['title']}](./{img})")

README_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"OK: Generated README.md with {len(images)} wallpapers.")
