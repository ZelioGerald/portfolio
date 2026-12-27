"""
scripts/generate_assets.py
---------------------------
Generates all placeholder visual assets for the portfolio with Pillow,
until real screenshots/GIFs/photos are available (see PHASE 2/3 in
PORTFOLIO_README.md: "Screenshots / short demo GIF of predictions in
action").

Everything here is 100% generated (gradients, blobs, line-art icons) —
no external images are fetched or embedded, so there's nothing to
license or attribute.

Run:
    source .venv/bin/activate
    pip install -r requirements-dev.txt
    python scripts/generate_assets.py

Regenerate any time by re-running this script; it overwrites its own
output files in static/img/.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_DIR = os.path.join(ROOT, "static", "img")
os.makedirs(IMG_DIR, exist_ok=True)

# A small, consistent palette across all generated placeholders.
# Primary brand treatment is a blue -> violet gradient (matches
# --accent-gradient in style.css) rather than one flat color, so the
# brand-identity assets (hero network, monogram, favicon) blend BLUE on
# one side toward VIOLET on the other. Teal-green is kept as a secondary
# accent specifically for the flagship (plant disease) artwork, as a nod
# to the project's agricultural subject without making the whole site
# read "green."
BLUE = (79, 109, 245)
BLUE_BRIGHT = (150, 169, 253)
BLUE_DIM = (33, 43, 97)
VIOLET = (139, 92, 246)
VIOLET_BRIGHT = (185, 163, 251)
VIOLET_DIM = (60, 45, 110)
TEAL = (43, 182, 126)
TEAL_BRIGHT = (111, 217, 171)
TEAL_DIM = (26, 77, 57)
SLATE_BLUE = (58, 107, 216)


def _lerp_color(c1, c2, t):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))

# Rotating complementary palette for project icons/cards (matches the
# CSS [data-accent] cycle: violet -> blue -> amber -> teal-green).
PALETTE = [
    VIOLET_BRIGHT,
    (143, 176, 255),   # blue
    (255, 211, 122),   # amber
    TEAL_BRIGHT,
]
TEXT_LIGHT = (235, 245, 240)
TEXT_DIM = (150, 175, 165)


def _font(size, bold=True):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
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


def _add_glow_blobs(img, blobs, blur=45):
    """blobs: list of (cx, cy, r, rgba)"""
    size = img.size
    overlay = Image.new("RGBA", size, (0, 0, 0, 0))
    bdraw = ImageDraw.Draw(overlay)
    for cx, cy, r, rgba in blobs:
        bdraw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba)
    overlay = overlay.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")


def _dot_grid(img, spacing=28, color=(255, 255, 255, 14)):
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    w, h = img.size
    for x in range(0, w, spacing):
        for y in range(0, h, spacing):
            draw.ellipse([x, y, x + 2, y + 2], fill=color)
    return Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")


# ---------------------------------------------------------------------------
# Flagship cover: leaf photo -> MobileNetV2 -> diagnosis pipeline
# ---------------------------------------------------------------------------

def make_flagship_card(path, size=(1200, 675)):
    img = _gradient_background(size, (14, 11, 24), (7, 9, 13))
    img = _add_glow_blobs(img, [
        (140, 560, 200, (*SLATE_BLUE, 70)),
        (1080, 100, 170, (*TEAL, 65)),
        (960, 580, 120, (*TEAL_DIM, 75)),
    ])
    img = _dot_grid(img)
    draw = ImageDraw.Draw(img)
    w, h = size

    stage_w, stage_h = 250, 250
    gap = 85
    total_w = stage_w * 3 + gap * 2
    start_x = (w - total_w) // 2
    y = (h - stage_h) // 2 - 10

    labels = ["Leaf Photo", "MobileNetV2", "Diagnosis"]
    sub = ["input image", "transfer learning", "92.78% acc."]

    centers = []
    for i, (label, s) in enumerate(zip(labels, sub)):
        x0 = start_x + i * (stage_w + gap)
        x1 = x0 + stage_w
        centers.append(((x0 + x1) // 2, y + stage_h // 2))
        # subtle drop shadow
        draw.rounded_rectangle([x0 + 6, y + 8, x1 + 6, y + stage_h + 8],
                                radius=24, fill=(0, 0, 0, 60))
        draw.rounded_rectangle(
            [x0, y, x1, y + stage_h], radius=24,
            outline=TEAL_BRIGHT if i == 1 else TEAL,
            width=3, fill=(14, 26, 21),
        )
        f_label = _font(28)
        f_sub = _font(18, bold=False)
        tw = draw.textlength(label, font=f_label)
        draw.text((x0 + (stage_w - tw) / 2, y + stage_h / 2 - 26),
                   label, font=f_label, fill=TEXT_LIGHT)
        tw2 = draw.textlength(s, font=f_sub)
        draw.text((x0 + (stage_w - tw2) / 2, y + stage_h / 2 + 10),
                   s, font=f_sub, fill=TEAL_BRIGHT)

    for i in range(2):
        x_from = centers[i][0] + stage_w // 2
        x_to = centers[i + 1][0] - stage_w // 2
        yy = centers[i][1]
        draw.line([(x_from, yy), (x_to, yy)], fill=TEAL, width=3)
        draw.polygon(
            [(x_to, yy), (x_to - 14, yy - 9), (x_to - 14, yy + 9)],
            fill=TEAL,
        )

    title_font = _font(38)
    draw.text((44, 40), "Plant Disease Detection System",
               font=title_font, fill=TEXT_LIGHT)
    tag_font = _font(20, bold=False)
    draw.text((44, 90), "Bean & groundnut leaf diagnosis — Python, TensorFlow, Flask",
               font=tag_font, fill=TEAL_BRIGHT)

    img.save(path, quality=93)


# ---------------------------------------------------------------------------
# Hero illustration: abstract neural-network motif
# ---------------------------------------------------------------------------

def make_hero_network(path, size=(760, 760)):
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    w, h = size
    cx, cy = w / 2, h / 2

    # Layered node layout resembling a neural net / data graph.
    layers = [4, 6, 6, 3]
    layer_x = [cx - 260, cx - 90, cx + 90, cx + 260]
    nodes = []
    for li, count in enumerate(layers):
        col = []
        for ni in range(count):
            spread = 420
            y = cy - spread / 2 + spread * (ni + 0.5) / count
            col.append((layer_x[li], y))
        nodes.append(col)

    n_layers = len(nodes)

    def layer_color(li, bright=False):
        t = li / (n_layers - 1)
        return _lerp_color(
            BLUE_BRIGHT if bright else BLUE_DIM,
            VIOLET_BRIGHT if bright else VIOLET_DIM,
            t,
        )

    # Connections (skip some for a less dense, cleaner look) — colored by
    # the midpoint between the two layers they bridge, so the whole graph
    # reads as a blue -> violet gradient left to right.
    for li in range(len(nodes) - 1):
        line_color = layer_color(li + 0.5)
        for i, a in enumerate(nodes[li]):
            for j, b in enumerate(nodes[li + 1]):
                if (i + j) % 2 == 0:
                    draw.line([a, b], fill=(*line_color, 130), width=2)

    # Outer glow ring
    ring_r = 330
    draw.ellipse([cx - ring_r, cy - ring_r, cx + ring_r, cy + ring_r],
                 outline=(*layer_color(n_layers / 2), 160), width=2)

    # Nodes
    for li, col in enumerate(nodes):
        r = 10 if li in (0, len(nodes) - 1) else 8
        node_color = layer_color(li, bright=True)
        glow_color = layer_color(li)
        for (x, y) in col:
            glow = Image.new("RGBA", size, (0, 0, 0, 0))
            gdraw = ImageDraw.Draw(glow)
            gdraw.ellipse([x - r * 3, y - r * 3, x + r * 3, y + r * 3],
                          fill=(*glow_color, 70))
            glow = glow.filter(ImageFilter.GaussianBlur(10))
            img = Image.alpha_composite(img, glow)
            draw = ImageDraw.Draw(img)
            draw.ellipse([x - r, y - r, x + r, y + r],
                         fill=node_color, outline=(8, 10, 14), width=2)

    img.save(path)


# ---------------------------------------------------------------------------
# About section: abstract geometric "avatar" (no real photo available)
# ---------------------------------------------------------------------------

def make_about_portrait(path, size=(640, 640)):
    img = _gradient_background(size, (22, 15, 44), (8, 6, 18))
    img = _add_glow_blobs(img, [
        (size[0] * 0.28, size[1] * 0.22, 190, (*BLUE, 55)),
        (size[0] * 0.78, size[1] * 0.82, 190, (*VIOLET, 60)),
    ])
    draw = ImageDraw.Draw(img)
    w, h = size

    # Concentric hex-ish rings to suggest "ML / data" without a literal
    # photo — alternating blue/violet so the rings themselves read as part
    # of the brand gradient.
    cx, cy = w / 2, h / 2
    ring_colors = [BLUE, VIOLET_DIM, VIOLET]
    for i, r in enumerate([230, 180, 130]):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                      outline=ring_colors[i % len(ring_colors)],
                      width=3)

    # Monogram
    font = _font(140)
    text = "ZG"
    tw = draw.textlength(text, font=font)
    draw.text((cx - tw / 2, cy - 90), text, font=font, fill=TEXT_LIGHT)

    sub_font = _font(26, bold=False)
    sub = "AI / ML ENGINEER"
    tw2 = draw.textlength(sub, font=sub_font)
    draw.text((cx - tw2 / 2, cy + 60), sub, font=sub_font,
               fill=_lerp_color(BLUE_BRIGHT, VIOLET_BRIGHT, 0.5))

    img.save(path, quality=93)


# ---------------------------------------------------------------------------
# Per-project cover cards with a simple line-art icon matching the project
# ---------------------------------------------------------------------------

def _icon_chatbot(draw, cx, cy, s, color):
    r = s * 0.9
    draw.rounded_rectangle([cx - r, cy - r * 0.7, cx + r, cy + r * 0.5],
                            radius=s * 0.3, outline=color, width=5)
    draw.polygon([(cx - r * 0.3, cy + r * 0.5), (cx - r * 0.1, cy + r * 0.5),
                  (cx - r * 0.3, cy + r * 0.9)], fill=color)
    for dx in (-0.4, 0, 0.4):
        draw.ellipse([cx + dx * r - 8, cy - 10, cx + dx * r + 8, cy + 10], fill=color)


def _icon_document(draw, cx, cy, s, color):
    w, h = s * 1.1, s * 1.5
    draw.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2],
                            radius=s * 0.15, outline=color, width=5)
    for i in range(4):
        y = cy - h / 2 + h * 0.28 + i * h * 0.16
        draw.line([(cx - w / 2 + w * 0.18, y), (cx + w / 2 - w * 0.18, y)],
                   fill=color, width=4)


def _icon_music(draw, cx, cy, s, color):
    # two notes connected by a beam
    note_r = s * 0.22
    x1, x2 = cx - s * 0.45, cx + s * 0.45
    base_y = cy + s * 0.5
    draw.ellipse([x1 - note_r, base_y - note_r, x1 + note_r, base_y + note_r], fill=color)
    draw.ellipse([x2 - note_r, base_y - note_r - s * 0.15, x2 + note_r, base_y + note_r - s * 0.15], fill=color)
    draw.line([(x1 + note_r * 0.7, base_y - note_r * 0.3), (x1 + note_r * 0.7, cy - s * 0.7)], fill=color, width=6)
    draw.line([(x2 + note_r * 0.7, base_y - note_r * 0.3 - s * 0.15), (x2 + note_r * 0.7, cy - s * 0.85)], fill=color, width=6)
    draw.line([(x1 + note_r * 0.7, cy - s * 0.7), (x2 + note_r * 0.7, cy - s * 0.85)], fill=color, width=6)


def _icon_pos(draw, cx, cy, s, color):
    w, h = s * 1.5, s * 1.1
    draw.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2],
                            radius=s * 0.12, outline=color, width=5)
    draw.line([(cx - w / 2, cy - h * 0.1), (cx + w / 2, cy - h * 0.1)], fill=color, width=4)
    for i in range(3):
        x = cx - w / 2 + w * 0.2 + i * w * 0.3
        draw.ellipse([x - 6, cy + h * 0.15, x + 6, cy + h * 0.15 + 12], fill=color)


def _icon_calculator(draw, cx, cy, s, color):
    w, h = s * 1.1, s * 1.5
    draw.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2],
                            radius=s * 0.15, outline=color, width=5)
    draw.rounded_rectangle([cx - w * 0.38, cy - h * 0.38, cx + w * 0.38, cy - h * 0.12],
                            radius=s * 0.06, outline=color, width=3)
    for row in range(3):
        for col in range(3):
            x = cx - w * 0.3 + col * w * 0.3
            y = cy + h * 0.02 + row * h * 0.17
            draw.ellipse([x - 7, y - 7, x + 7, y + 7], fill=color)


ICONS = {
    "chatbot": _icon_chatbot,
    "document": _icon_document,
    "music": _icon_music,
    "pos": _icon_pos,
    "calculator": _icon_calculator,
}


def make_project_thumb(path, title, icon_key, accent=None, size=(900, 560)):
    accent = accent or VIOLET_BRIGHT
    accent_dim = tuple(max(0, c // 3) for c in accent)
    img = _gradient_background(size, (19, 14, 34), (8, 6, 16))
    img = _add_glow_blobs(img, [
        (size[0] * 0.8, size[1] * 0.2, 180, (*accent_dim, 85)),
        (size[0] * 0.15, size[1] * 0.85, 150, (*SLATE_BLUE, 45)),
    ])
    img = _dot_grid(img, spacing=34, color=(255, 255, 255, 10))
    draw = ImageDraw.Draw(img)
    w, h = size

    draw.rounded_rectangle([32, 32, w - 32, h - 32], radius=26,
                            outline=accent_dim, width=3)

    # window chrome dots
    for i, color in enumerate([(230, 100, 100), (230, 190, 90), (100, 210, 140)]):
        draw.ellipse([64 + i * 32, 60, 64 + i * 32 + 18, 78], fill=color)

    # icon
    icon_fn = ICONS.get(icon_key)
    if icon_fn:
        icon_fn(draw, w / 2, h / 2 - 50, 70, accent)

    f_title = _font(38)
    words = title.split(" ")
    wrapped, cur = [], ""
    for word in words:
        test = (cur + " " + word).strip()
        if draw.textlength(test, font=f_title) > w - 160:
            wrapped.append(cur)
            cur = word
        else:
            cur = test
    if cur:
        wrapped.append(cur)

    ty = h - 140
    for line in wrapped:
        tw = draw.textlength(line, font=f_title)
        draw.text(((w - tw) / 2, ty), line, font=f_title, fill=TEXT_LIGHT)
        ty += 46

    img.save(path, quality=92)


# ---------------------------------------------------------------------------
# Favicon
# ---------------------------------------------------------------------------

def make_favicon(path, size=(256, 256)):
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    w, h = size
    draw.rounded_rectangle([0, 0, w, h], radius=56, fill=(11, 8, 24, 255))
    font = _font(150)
    text = "Z"
    tw = draw.textlength(text, font=font)
    draw.text(((w - tw) / 2, h / 2 - 100), text, font=font,
               fill=_lerp_color(BLUE_BRIGHT, VIOLET_BRIGHT, 0.5))
    img.save(path)


PROJECT_ICON_MAP = {
    "Simple Chatbot": "chatbot",
    "Real-Time Document Editor": "document",
    "Online Music Library": "music",
    "Restaurant Point-of-Sale System": "pos",
    "Calculator & Notification System": "calculator",
}


def main():
    make_flagship_card(os.path.join(IMG_DIR, "flagship-cover.jpg"))
    make_hero_network(os.path.join(IMG_DIR, "hero-network.png"))
    make_about_portrait(os.path.join(IMG_DIR, "about-portrait.jpg"))
    make_favicon(os.path.join(IMG_DIR, "favicon.png"))

    from content import SECONDARY_PROJECTS  # local import to avoid app side-effects

    for index, proj in enumerate(SECONDARY_PROJECTS):
        # content.py sets each project's "image" to /static/img/<slug>.jpg —
        # keep this slug rule in sync with that file. The accent color
        # cycles the same way as the template's data-accent="{{ loop.index0
        # % 4 }}" so generated artwork matches each card's hover color.
        slug = proj["name"].lower().replace(" ", "-").replace("&", "and")
        slug = "".join(c for c in slug if c.isalnum() or c == "-")
        out = os.path.join(IMG_DIR, f"{slug}.jpg")
        icon_key = PROJECT_ICON_MAP.get(proj["name"], "document")
        accent = PALETTE[index % len(PALETTE)]
        make_project_thumb(out, proj["name"], icon_key, accent=accent)

    print("Generated placeholder assets in", IMG_DIR)


if __name__ == "__main__":
    import sys

    sys.path.insert(0, ROOT)
    main()
