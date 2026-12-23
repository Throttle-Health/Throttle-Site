"""Checks the fixed set of app images (README.md, "App images"). Run: python3 tools/check_images.py"""
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Width, lowest and highest height. A phone screen may be taller than its frame: the page shows the top, or slides over it.
PHONE = (900, 1240, 2800)
IMAGES = {
    "readiness.jpg": PHONE, "sleep.jpg": PHONE, "plan.jpg": PHONE, "plan-run.jpg": PHONE, "effort.jpg": PHONE,
    "run.jpg": PHONE, "insights.jpg": PHONE, "goals.jpg": (900, 497, 497), "watch-workout.jpg": (422, 514, 514),
}
MAX_BYTES = 400_000


def jpeg_size(data):
    """Width and height from the JPEG header, or None when the file is not a JPEG."""
    if data[:2] != b"\xff\xd8":
        return None
    at = 2
    while at + 9 < len(data):
        if data[at] != 0xFF:
            return None
        marker, length = data[at + 1], struct.unpack(">H", data[at + 2:at + 4])[0]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[at + 5:at + 9])
            return width, height
        at += 2 + length
    return None


def check(root=ROOT):
    faults, used = [], set()
    folder = root / "assets" / "app"
    for name, size in IMAGES.items():
        file = folder / name
        if not file.exists():
            faults.append(f"{name}: missing")
            continue
        data = file.read_bytes()
        width, low, high = size
        found = jpeg_size(data)
        if not found or found[0] != width or not low <= found[1] <= high:
            height = low if low == high else f"{low} to {high}"
            faults.append(f"{name}: must be a JPEG of {width} x {height}, is {found or 'not a JPEG'}")
        if len(data) > MAX_BYTES:
            faults.append(f"{name}: {len(data) // 1000} kB, at most {MAX_BYTES // 1000} kB")
    for file in folder.iterdir():
        if file.name not in IMAGES and file.name != "images.css":
            faults.append(f"{file.name}: not in the fixed set")
    for page in sorted(root.rglob("*.html")):
        name = page.relative_to(root)
        for tag in re.findall(r"<img\b[^>]*>", page.read_text(encoding="utf-8")):
            source = re.search(r'src="([^"]*)"', tag).group(1)
            if source.endswith(".svg"):
                continue
            image = source.rsplit("/", 1)[-1]
            if "assets/app/" not in source or image not in IMAGES:
                faults.append(f"{name}: {source} is outside the fixed set")
                continue
            used.add(image)
            alt = re.search(r'alt="([^"]*)"', tag)
            text = re.sub(r"from 1 to 10", "", alt.group(1)) if alt else ""
            if not text or re.search(r"\d", text):
                faults.append(f"{name}: the alt text of {image} must exist and name no number")
            if not re.search(r'class="app[ "]', tag):
                faults.append(f"{name}: {image} has no frame (class app)")
    faults += [f"{name}: used on no page" for name in IMAGES if name not in used]
    return faults


if __name__ == "__main__":
    found = check()
    print("\n".join(found) if found else f"All {len(IMAGES)} app images are in order.")
    sys.exit(1 if found else 0)
