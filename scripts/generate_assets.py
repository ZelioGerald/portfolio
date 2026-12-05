"""
scripts/generate_assets.py
---------------------------
Generates placeholder visual assets for the portfolio with Pillow, until
real screenshots/GIFs of each project are available (see PHASE 2/3 in
PORTFOLIO_README.md: "Screenshots / short demo GIF of predictions in
action").

Run:
    source .venv/bin/activate
    pip install -r requirements-dev.txt
    python scripts/generate_assets.py

Regenerate any time by re-running this script; it overwrites its own
output files in static/img/.
"""

import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_DIR = os.path.join(ROOT, "static", "img")
os.makedirs(IMG_DIR, exist_ok=True)

# A small, consistent palette across all generated placeholders.
BG_DARK = (15, 23, 20)
ACCENT_GREEN = (60, 200, 130)
ACCENT_GREEN_DIM = (35, 110, 75)
TEXT_LIGHT = (235, 245, 240)


def _font(size):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def _gradient_background(size, top, bottom):
    w, h = size
    base = Image.new("RGB", size, top)
    draw = ImageDraw.Draw(base)
    for y in range(h):
        t = y / max(h - 1, 1)
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        draw.line([(0, y), (w, y)], fill=(r, g, b))
    return base


def make_flagship_card(path, size=(1200, 675)):
    """A card illustrating the leaf-photo -> model -> diagnosis pipeline."""
    img = _gradient_background(size, (10, 22, 18), (8, 14, 12))
    draw = ImageDraw.Draw(img)
    w, h = size

    # Decorative leaf-like blobs in the background.
    for cx, cy, r in [(140, 520, 160), (1060, 120, 140), (980, 560, 90)]:
        blob = Image.new("RGBA", size, (0, 0, 0, 0))
        bdraw = ImageDraw.Draw(blob)
        bdraw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*ACCENT_GREEN_DIM, 90))
        blob = blob.filter(ImageFilter.GaussianBlur(40))
        img.paste(Image.alpha_composite(img.convert("RGBA"), blob).convert("RGB"))

    draw = ImageDraw.Draw(img)

    # Three pipeline stages: Leaf photo -> MobileNetV2 -> Diagnosis
    stage_w, stage_h = 260, 260
    gap = 90
    total_w = stage_w * 3 + gap * 2
    start_x = (w - total_w) // 2
    y = (h - stage_h) // 2 - 30

    labels = ["Leaf Photo", "MobileNetV2", "Diagnosis"]
    sub = ["input image", "transfer learning", "92.78% acc."]

    centers = []
    for i, (label, s) in enumerate(zip(labels, sub)):
        x0 = start_x + i * (stage_w + gap)
        x1 = x0 + stage_w
        centers.append(((x0 + x1) // 2, y + stage_h // 2))
        draw.rounded_rectangle(
            [x0, y, x1, y + stage_h], radius=24,
            outline=ACCENT_GREEN, width=3, fill=(16, 28, 23),
        )
        f_label = _font(30)
        f_sub = _font(20)
        tw = draw.textlength(label, font=f_label)
        draw.text((x0 + (stage_w - tw) / 2, y + stage_h / 2 - 28),
                   label, font=f_label, fill=TEXT_LIGHT)
        tw2 = draw.textlength(s, font=f_sub)
        draw.text((x0 + (stage_w - tw2) / 2, y + stage_h / 2 + 10),
                   s, font=f_sub, fill=ACCENT_GREEN)

    # Arrows between stages.
    for i in range(2):
        x_from = centers[i][0] + stage_w // 2
        x_to = centers[i + 1][0] - stage_w // 2
        yy = centers[i][1]
        draw.line([(x_from, yy), (x_to, yy)], fill=ACCENT_GREEN, width=4)
        draw.polygon(
            [(x_to, yy), (x_to - 16, yy - 10), (x_to - 16, yy + 10)],
            fill=ACCENT_GREEN,
        )

    title_font = _font(40)
    draw.text((40, 40), "Plant Disease Detection System",
               font=title_font, fill=TEXT_LIGHT)
    tag_font = _font(22)
    draw.text((40, 92), "Bean & groundnut leaf diagnosis — Python, TensorFlow, Flask",
               font=tag_font, fill=ACCENT_GREEN)

    img.save(path, quality=92)


def make_project_thumb(path, title, size=(900, 560)):
    img = _gradient_background(size, (14, 18, 22), (9, 11, 14))
    draw = ImageDraw.Draw(img)
    w, h = size

    draw.rounded_rectangle([40, 40, w - 40, h - 40], radius=28,
                            outline=ACCENT_GREEN_DIM, width=3)

    # Abstract "code window" dots.
    for i, color in enumerate([(230, 100, 100), (230, 190, 90), (100, 210, 140)]):
        draw.ellipse([70 + i * 36, 70, 70 + i * 36 + 20, 90], fill=color)

    f_title = _font(42)
    lines = title.split(" ")
    # simple wrap to keep within card width
    wrapped, cur = [], ""
    for word in lines:
        test = (cur + " " + word).strip()
        if draw.textlength(test, font=f_title) > w - 160:
            wrapped.append(cur)
            cur = word
        else:
            cur = test
    if cur:
        wrapped.append(cur)

    ty = h / 2 - (len(wrapped) * 50) / 2
    for line in wrapped:
        tw = draw.textlength(line, font=f_title)
        draw.text(((w - tw) / 2, ty), line, font=f_title, fill=TEXT_LIGHT)
        ty += 54

    img.save(path, quality=92)


def main():
    make_flagship_card(os.path.join(IMG_DIR, "flagship-cover.jpg"))

    from content import SECONDARY_PROJECTS  # local import to avoid app side-effects

    for proj in SECONDARY_PROJECTS:
        # content.py sets each project's "image" to /static/img/<slug>.jpg —
        # keep this slug rule in sync with that file.
        slug = proj["name"].lower().replace(" ", "-").replace("&", "and")
        slug = "".join(c for c in slug if c.isalnum() or c == "-")
        out = os.path.join(IMG_DIR, f"{slug}.jpg")
        make_project_thumb(out, proj["name"])

    print("Generated placeholder assets in", IMG_DIR)


if __name__ == "__main__":
    import sys

    sys.path.insert(0, ROOT)
    main()
