#!/usr/bin/env python3
"""Generate the local editorial plates for Janine XVIII.

Everything is produced procedurally (silk, candlelight, palm shadows, a
back-view portrait silhouette and a typographic cover) so the invitation
looks finished offline. Replace files in assets/editorial/ with real
photography when it is available — the layout only depends on aspect ratio.
"""

import math
import os
import random

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "editorial")
os.makedirs(OUT, exist_ok=True)

CREAM = (249, 246, 240)
CHAMPAGNE = (239, 233, 223)
BLUSH = (234, 216, 215)
INK = (30, 27, 24)
GOLD = (184, 134, 11)
ESPRESSO = (43, 34, 28)
ROSE = (192, 132, 151)


def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def mix(c1, c2, t):
    t = clamp(t)
    return tuple(int(round(c1[i] + (c2[i] - c1[i]) * t)) for i in range(3))


def smooth(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def vgrad(size, top, bottom):
    w, h = size
    img = Image.new("RGB", size)
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        draw.line([(0, y), (w, y)], fill=mix(top, bottom, smooth(t)))
    return img


def radial_mask(size, center, radius, falloff=2.2):
    """Soft radial mask built small, then upscaled."""
    w, h = size
    sw = max(24, w // 10)
    sh = max(24, h // 10)
    cx, cy = center[0] * sw, center[1] * sh
    r = max(1.0, radius * max(sw, sh))
    small = Image.new("L", (sw, sh), 0)
    px = small.load()
    for y in range(sh):
        for x in range(sw):
            d = math.hypot(x - cx, y - cy) / r
            if d < 1.0:
                px[x, y] = int(255 * ((1.0 - d) ** falloff))
    return small.resize(size, Image.Resampling.LANCZOS)


def add_glow(img, center, radius, color, strength=0.55, falloff=2.0):
    """Additive light bloom."""
    mask = radial_mask(img.size, center, radius, falloff)
    mask = mask.point(lambda v: int(v * strength))
    lit = Image.new("RGB", img.size, color)
    lit = Image.composite(lit, Image.new("RGB", img.size, (0, 0, 0)), mask)
    return ImageChops.screen(img, lit)


def add_shade(img, center, radius, color=(20, 16, 13), strength=0.5, falloff=1.8):
    mask = radial_mask(img.size, center, radius, falloff)
    mask = mask.point(lambda v: int(v * strength))
    shade = Image.new("RGB", img.size, color)
    return Image.composite(shade, img, mask)


def vignette(img, strength=0.4, radius=0.78, falloff=2.2):
    w, h = img.size
    mask = radial_mask((w, h), (0.5, 0.5), radius, falloff)
    inv = ImageOps.invert(mask)
    inv = inv.point(lambda v: int(v * strength))
    dark = Image.new("RGB", (w, h), (23, 18, 14))
    return Image.composite(dark, img, inv)


def finish(img, grain=0.09, contrast=1.03, saturation=1.0, blur=0.0, vig=0.35):
    if blur:
        img = img.filter(ImageFilter.GaussianBlur(blur))
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Color(img).enhance(saturation)
    noise = Image.effect_noise(img.size, 26).convert("RGB")
    grain_layer = ImageChops.soft_light(img, noise)
    img = Image.blend(img, grain_layer, grain)
    if vig:
        img = vignette(img, vig)
    # gentle filmic lift in the blacks
    img = img.point(lambda v: int(5 + v * 0.975))
    return img


def save(img, name, quality=90):
    path = os.path.join(OUT, name)
    img.convert("RGB").save(path, "JPEG", quality=quality, optimize=True, progressive=True)
    print("wrote", path, img.size)


# ---------------------------------------------------------------------------
# Portrait plate (stylised back-view silhouette)
# ---------------------------------------------------------------------------

def bezier(p0, p1, p2, steps=18):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        pts.append((x, y))
    return pts


def portrait_plate(w, h, dark=False, close=False, seed=4):
    S = 2
    W, H = w * S, h * S
    rnd = random.Random(seed)

    if dark:
        img = vgrad((W, H), (58, 44, 35), (18, 14, 12))
        img = add_glow(img, (0.24, 0.72), 0.55, (255, 186, 118), 0.3, 2.2)
        img = add_shade(img, (0.85, 0.12), 0.6, (10, 8, 7), 0.4, 1.6)
    else:
        img = vgrad((W, H), (247, 238, 225), (211, 188, 173))
        img = add_glow(img, (0.27, 0.14), 0.6, (255, 244, 224), 0.55, 2.0)
        img = add_shade(img, (0.86, 0.96), 0.55, (140, 102, 83), 0.22, 1.8)

    draw = ImageDraw.Draw(img)
    aw = W * 0.62
    top = -H * 0.14
    left = (W - aw) / 2
    arch_color = (196, 163, 108) if not dark else (128, 102, 60)
    draw.arc([left, top, left + aw, top + aw], 180, 360, fill=arch_color, width=max(1, int(H / 640)))
    draw.line([(left, top + aw / 2), (left, H * 0.9)], fill=arch_color, width=max(1, int(H / 760)))
    draw.line([(left + aw, top + aw / 2), (left + aw, H * 0.9)], fill=arch_color, width=max(1, int(H / 760)))

    head_w = W * (0.27 if close else 0.176)
    head_top = H * (0.04 if close else 0.17)
    head_bottom = head_top + head_w * 1.3
    cx = W * (0.47 if close else 0.5)

    head = [cx - head_w / 2, head_top, cx + head_w / 2, head_bottom]
    bun_r = head_w * (0.23 if close else 0.21)
    bun_cx = cx + head_w * 0.34
    bun_cy = head_bottom - head_w * 0.16
    bun = [bun_cx - bun_r, bun_cy - bun_r, bun_cx + bun_r, bun_cy + bun_r]

    neck_top = head_bottom - head_w * 0.06
    neck = [cx - head_w * 0.23, neck_top, cx + head_w * 0.23,
            head_bottom + H * (0.06 if close else 0.05)]

    body_top = neck[3] - head_w * 0.03
    shoulder_drop = H * (0.05 if close else 0.052)
    shoulder_x = head_w * (2.15 if close else 2.25)

    pts = [(cx - head_w * 0.3, body_top)]
    pts += bezier((cx - head_w * 0.3, body_top),
                  (cx - head_w * 0.95, body_top + shoulder_drop * 0.15),
                  (cx - shoulder_x, body_top + shoulder_drop))
    pts += [(W * (0.1 if close else 0.13), H * 0.8), (W * (0.08 if close else 0.11), H)]
    pts += [(W * (0.92 if close else 0.89), H), (W * (0.9 if close else 0.87), H * 0.8)]
    pts += [(cx + shoulder_x, body_top + shoulder_drop)]
    pts += list(reversed(bezier((cx + head_w * 0.3, body_top),
                                (cx + head_w * 0.95, body_top + shoulder_drop * 0.15),
                                (cx + shoulder_x, body_top + shoulder_drop))))
    pts += [(cx + head_w * 0.3, body_top)]

    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse(head, fill=255)
    md.ellipse(bun, fill=255)
    md.rounded_rectangle(neck, radius=head_w * 0.16, fill=255)
    md.polygon(pts, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(W / 1200))

    sheen = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sheen)
    for i in range(7):
        sx = W * (0.16 + i * 0.115)
        sd.line(
            [(sx, body_top + H * 0.06),
             (sx - W * 0.06 + rnd.uniform(-W * 0.02, W * 0.02), H)],
            fill=(255, 242, 225, 26 if not dark else 20),
            width=max(3, int(W / 300)),
        )
    sheen = sheen.filter(ImageFilter.GaussianBlur(W / 260))

    figure = vgrad((W, H), (66, 49, 39) if not dark else (48, 35, 28), (27, 21, 18))
    figure = add_glow(figure, (0.5, 0.5), 0.34, (132, 96, 66), 0.35, 2.0)
    figure = add_shade(figure, (0.5, 0.94), 0.5, (12, 9, 8), 0.25, 1.6)
    figure = Image.alpha_composite(figure.convert("RGBA"), sheen).convert("RGB")

    hair_mask = Image.new("L", (W, H), 0)
    hd = ImageDraw.Draw(hair_mask)
    hd.ellipse([head[0] - head_w * 0.03, head[1] - head_w * 0.04,
                head[2] + head_w * 0.03, head[3] + head_w * 0.02], fill=255)
    hd.ellipse(bun, fill=255)
    hd.rounded_rectangle([neck[0], neck[1] - head_w * 0.1, neck[2], neck[1] + head_w * 0.2], fill=255)
    hair_mask = hair_mask.filter(ImageFilter.GaussianBlur(W / 1400))
    hair = Image.new("RGB", (W, H), (32, 24, 19) if not dark else (22, 17, 14))
    figure = Image.composite(hair, figure, hair_mask)

    img.paste(figure, (0, 0), mask)

    # soft sheen through the hair
    hair_light = Image.new("RGB", (W, H), (0, 0, 0))
    hair_light = add_glow(
        hair_light,
        ((head[0] + head_w * 0.4) / W, (head[1] + head_w * 0.45) / H),
        0.09,
        (188, 142, 96),
        0.85,
        2.2,
    )
    hair_light = Image.composite(hair_light, Image.new("RGB", (W, H), (0, 0, 0)), hair_mask)
    img = ImageChops.screen(img, hair_light)

    # fine chain + pendant across the nape
    chain = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(chain)
    chain_y = neck[3] - head_w * 0.05
    chain_pts = bezier(
        (cx - head_w * 0.27, chain_y),
        (cx, chain_y + head_w * 0.46),
        (cx + head_w * 0.27, chain_y),
        28,
    )
    cd.line(chain_pts, fill=(226, 185, 116, 235), width=max(2, int(W / 800)), joint="curve")
    px, py = chain_pts[len(chain_pts) // 2]
    pr = head_w * 0.045
    cd.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(244, 214, 150, 245))
    cd.ellipse([px - pr * 0.35, py - pr * 0.55, px + pr * 0.1, py], fill=(255, 248, 224, 255))
    chain = chain.filter(ImageFilter.GaussianBlur(W / 1400))
    img = Image.alpha_composite(img.convert("RGBA"), chain).convert("RGB")

    shifted = ImageChops.offset(mask, int(W * 0.011), 0)
    edge = ImageChops.subtract(mask, shifted).filter(ImageFilter.GaussianBlur(W / 220))
    rim_color = (232, 194, 128) if not dark else (255, 201, 135)
    rim = Image.new("RGB", (W, H), rim_color)
    rim = Image.composite(rim, Image.new("RGB", (W, H), (0, 0, 0)), edge.point(lambda v: int(v * 0.85)))
    img = ImageChops.screen(img, rim)

    if dark:
        for _ in range(16):
            gx = rnd.uniform(0.55, 1.05)
            gy = rnd.uniform(0.25, 1.0)
            img = add_glow(img, (gx, gy), rnd.uniform(0.02, 0.07), (255, 176, 96), 0.25, 2.2)

    return img.resize((w, h), Image.Resampling.LANCZOS)


def silk(w, h, shadow, mid, light, seed=3):
    """Smooth satin folds rendered as a low-res interference field."""
    random.seed(seed)
    small = (max(160, w // 6), max(160, h // 6))
    sw, sh = small
    img = Image.new("RGB", small)
    px = img.load()
    phase = random.random() * 6

    for y in range(sh):
        ny = y / sh
        for x in range(sw):
            nx = x / sw
            v = (
                math.sin(nx * 8.6 + 1.7 * math.sin(ny * 3.1 + phase)) * 0.5
                + math.sin(nx * 3.4 - ny * 2.8 + 1.2) * 0.3
                + math.sin(ny * 7.2 + nx * 1.4 + phase) * 0.22
            )
            t = smooth(0.5 + 0.5 * v)
            sheen = (
                math.exp(-((nx - 0.3) ** 2) / 0.02) * 0.32
                + math.exp(-((nx - 0.74) ** 2) / 0.035) * 0.18
            )
            glow = 1.0 - 0.5 * abs(ny - 0.42)
            t = clamp(t * 0.78 + sheen + 0.12 * glow)
            if t < 0.5:
                color = mix(shadow, mid, t * 2)
            else:
                color = mix(mid, light, (t - 0.5) * 2)
            px[x, y] = color

    img = img.resize((w, h), Image.Resampling.BICUBIC)
    img = img.filter(ImageFilter.GaussianBlur(max(0.8, w / 1400)))
    return img


def palm_shadow(w, h):
    wall = vgrad((w, h), (249, 240, 226), (214, 192, 172))
    wall = add_glow(wall, (0.28, 0.18), 0.55, (255, 243, 218), 0.55, 2.0)
    wall = add_shade(wall, (0.85, 0.92), 0.6, (120, 91, 68), 0.22, 1.6)

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    rnd = random.Random(8)

    def frond(ox, oy, angle, length, leaflets=30, spin=0.0):
        for i in range(leaflets):
            t = i / leaflets
            bend = math.sin(t * 3.0 + spin) * length * 0.1
            cx = ox + math.cos(angle) * length * t - math.sin(angle) * bend
            cy = oy + math.sin(angle) * length * t + math.cos(angle) * bend
            size = (1 - t) ** 0.65 * length * 0.25
            for side in (-1, 1):
                for spread in (0.65, 0.95, 1.25, 1.55):
                    ex = cx + math.cos(angle + side * spread) * size * rnd.uniform(0.7, 1.05)
                    ey = cy + math.sin(angle + side * spread) * size * rnd.uniform(0.7, 1.05)
                    draw.line([(cx, cy), (ex, ey)], fill=(82, 58, 42, 175),
                              width=max(2, int(w / 340)))

    frond(-w * 0.08, h * 0.02, 0.55, w * 0.72, spin=0.5)
    frond(-w * 0.04, h * 0.1, 0.92, w * 0.6, spin=1.6)
    frond(w * 0.02, -h * 0.06, 0.3, w * 0.7, spin=2.4)
    frond(-w * 0.1, h * 0.26, 1.18, w * 0.5, spin=3.1)

    overlay = overlay.filter(ImageFilter.GaussianBlur(max(2, w / 320)))
    wall = Image.alpha_composite(wall.convert("RGBA"), overlay).convert("RGB")
    wall = add_glow(wall, (0.68, 0.3), 0.32, (255, 236, 205), 0.32, 2.4)
    return wall


def window_light(w, h):
    wall = vgrad((w, h), (247, 236, 220), (214, 191, 170))
    wall = add_shade(wall, (0.05, 0.95), 0.6, (140, 106, 80), 0.2, 1.7)
    arch_w = w * 0.48
    arch_h = h * 0.74
    left = (w - arch_w) / 2
    top = h * 0.09
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    md.rectangle([left, top + arch_w / 2, left + arch_w, top + arch_h], fill=255)
    md.ellipse([left, top, left + arch_w, top + arch_w], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(w / 220))
    light = Image.new("RGB", (w, h), (255, 240, 210))
    wall = Image.composite(light, wall, mask.point(lambda v: int(v * 0.94)))

    bars = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bars)
    for i in range(1, 4):
        y = top + arch_h * i / 4
        bd.line([(left, y), (left + arch_w, y)], fill=(110, 80, 54, 115), width=max(3, int(w / 220)))
    bd.line([(w / 2, top), (w / 2, top + arch_h)], fill=(110, 80, 54, 105), width=max(3, int(w / 220)))
    bars = bars.filter(ImageFilter.GaussianBlur(w / 900))
    wall = Image.alpha_composite(wall.convert("RGBA"), bars).convert("RGB")

    band = Image.new("L", (w, h), 0)
    bdd = ImageDraw.Draw(band)
    bdd.polygon([(w * 0.52, 0), (w * 0.92, 0), (w, h), (w * 0.6, h)], fill=120)
    band = band.filter(ImageFilter.GaussianBlur(w / 40))
    wall = Image.composite(Image.new("RGB", (w, h), (255, 232, 194)), wall, band)

    # soft mullion shadow across the floor
    floor_shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    fd = ImageDraw.Draw(floor_shadow)
    fd.polygon([(left, top + arch_h), (left + arch_w, top + arch_h),
                (left + arch_w + w * 0.1, h), (left - w * 0.1, h)], fill=(96, 70, 50, 60))
    floor_shadow = floor_shadow.filter(ImageFilter.GaussianBlur(w / 60))
    wall = Image.alpha_composite(wall.convert("RGBA"), floor_shadow).convert("RGB")

    for _ in range(22):
        cx, cy = random.random(), random.random()
        wall = add_glow(wall, (cx, cy), 0.012, (255, 246, 224), 0.3, 1.2)
    return wall


# ---------------------------------------------------------------------------
# Candlelight + keepsakes
# ---------------------------------------------------------------------------

def candlelight(w, h, seed=6):
    rnd = random.Random(seed)
    img = vgrad((w, h), (38, 30, 25), (15, 12, 10))
    img = add_glow(img, (0.52, 0.52), 0.5, (255, 172, 96), 0.16, 2.4)
    img = add_shade(img, (0.5, 0.06), 0.7, (8, 7, 6), 0.35, 1.5)

    positions = [(0.18, 0.55), (0.34, 0.43), (0.5, 0.6), (0.66, 0.4), (0.82, 0.54)]
    flames = []

    for cx, top in positions:
        cx *= w
        top *= h
        cw = w * rnd.uniform(0.032, 0.05)
        bottom = h * 0.84
        top = min(top, bottom - h * 0.1)

        hw = cw * 2.2
        ImageDraw.Draw(img).ellipse(
            [cx - hw / 2, bottom - h * 0.012, cx + hw / 2, bottom + h * 0.018],
            fill=(64, 48, 30),
        )

        body = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        bd = ImageDraw.Draw(body)
        bd.rounded_rectangle([cx - cw / 2, top, cx + cw / 2, bottom],
                             radius=cw * 0.18, fill=(233, 216, 188, 255))
        bd.rectangle([cx + cw * 0.18, top, cx + cw / 2, bottom], fill=(188, 164, 132, 90))
        bd.rectangle([cx - cw / 2, top, cx - cw * 0.24, bottom], fill=(255, 244, 224, 80))
        body = body.filter(ImageFilter.GaussianBlur(max(0.6, w / 1600)))
        img = Image.alpha_composite(img.convert("RGBA"), body).convert("RGB")

        flames.append((cx, top - h * 0.028, cw))

    for cx, flame_y, cw in flames:
        img = add_glow(img, (cx / w, flame_y / h), 0.24, (255, 158, 58), 0.5, 2.4)
        img = add_glow(img, (cx / w, flame_y / h), 0.09, (255, 216, 148), 0.55, 2.0)

        flame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        fd = ImageDraw.Draw(flame)
        fw = cw * 0.42
        fd.ellipse([cx - fw / 2, flame_y - fw * 1.25, cx + fw / 2, flame_y + fw * 0.5],
                   fill=(255, 196, 96, 255))
        fd.ellipse([cx - fw * 0.24, flame_y - fw * 0.6, cx + fw * 0.24, flame_y + fw * 0.3],
                   fill=(255, 248, 222, 255))
        flame = flame.filter(ImageFilter.GaussianBlur(w / 1600))
        img = Image.alpha_composite(img.convert("RGBA"), flame).convert("RGB")

    bokeh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bokeh)
    for _ in range(26):
        bx, by = rnd.uniform(0, w), rnd.uniform(h * 0.2, h)
        r = rnd.uniform(w * 0.004, w * 0.02)
        bd.ellipse([bx - r, by - r, bx + r, by + r], fill=(255, 186, 104, rnd.randint(18, 52)))
    bokeh = bokeh.filter(ImageFilter.GaussianBlur(w / 240))
    img = Image.alpha_composite(img.convert("RGBA"), bokeh).convert("RGB")
    return img


def treasures(w, h):
    img = silk(w, h, (172, 142, 108), (228, 209, 182), (255, 248, 233), seed=31)
    img = add_glow(img, (0.3, 0.2), 0.5, (255, 246, 226), 0.35, 2.2)

    shadows = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadows)
    for cx, cy, rx, ry in [(0.36, 0.62, 0.2, 0.07), (0.66, 0.5, 0.15, 0.05), (0.52, 0.78, 0.14, 0.045)]:
        sd.ellipse([(cx - rx) * w, (cy - ry) * h, (cx + rx) * w, (cy + ry) * h],
                   fill=(84, 58, 38, 110))
    shadows = shadows.filter(ImageFilter.GaussianBlur(w / 70))
    img = Image.alpha_composite(img.convert("RGBA"), shadows).convert("RGB")

    def ring(cx, cy, rx, ry, thick):
        layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        bbox = [(cx - rx) * w, (cy - ry) * h, (cx + rx) * w, (cy + ry) * h]
        d.ellipse(bbox, outline=(92, 66, 26, 255), width=thick + 5)
        inset = thick
        d.ellipse([bbox[0] + inset, bbox[1] + inset * 0.6, bbox[2] - inset, bbox[3] - inset * 0.6],
                  outline=(198, 152, 60, 255), width=thick)
        d.ellipse([bbox[0] + inset * 2, bbox[1] + inset * 1.2, bbox[2] - inset * 2, bbox[3] - inset * 1.2],
                  outline=(247, 224, 166, 190), width=max(1, thick // 3))
        return layer.filter(ImageFilter.GaussianBlur(w / 1200))

    img = Image.alpha_composite(img.convert("RGBA"), ring(0.35, 0.6, 0.2, 0.085, 16)).convert("RGB")
    img = Image.alpha_composite(img.convert("RGBA"), ring(0.67, 0.48, 0.14, 0.062, 12)).convert("RGB")
    img = Image.alpha_composite(img.convert("RGBA"), ring(0.53, 0.79, 0.11, 0.05, 10)).convert("RGB")

    pearls = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pearls)
    count = 24
    for i in range(count):
        t = i / (count - 1)
        px = (0.13 + 0.72 * t) * w + math.sin(t * 7.2) * w * 0.035
        py = (0.28 + 0.42 * t) * h + math.sin(t * 5.4) * h * 0.04
        r = w * 0.0115
        pd.ellipse([px - r * 1.2, py + r * 0.3, px + r * 1.2, py + r * 0.75], fill=(70, 50, 34, 100))
        pd.ellipse([px - r, py - r, px + r, py + r], fill=(244, 235, 220, 255))
        pd.ellipse([px - r * 0.5, py - r * 0.55, px + r * 0.12, py - r * 0.05], fill=(255, 253, 246, 255))
        pd.ellipse([px + r * 0.25, py + r * 0.2, px + r * 0.7, py + r * 0.6], fill=(214, 198, 176, 160))
    pearls = pearls.filter(ImageFilter.GaussianBlur(w / 900))
    img = Image.alpha_composite(img.convert("RGBA"), pearls).convert("RGB")
    return img


def rose_plate(w, h, seed=9):
    img = silk(w, h, (168, 120, 112), (218, 174, 164), (250, 231, 219), seed=seed)
    img = add_glow(img, (0.35, 0.22), 0.5, (255, 240, 228), 0.32, 2.2)
    rnd = random.Random(seed)
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))

    for _ in range(9):
        pw = int(rnd.uniform(0.2, 0.36) * w)
        ph = int(pw * rnd.uniform(0.55, 0.78))
        petal = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        d = ImageDraw.Draw(petal)
        d.ellipse([0, 0, pw - 1, ph - 1], fill=(196, 138, 132, 190))
        d.ellipse([pw * 0.12, ph * 0.08, pw * 0.88, ph * 0.94], fill=(222, 169, 158, 175))
        d.ellipse([pw * 0.3, ph * 0.24, pw * 0.74, ph * 0.82], fill=(240, 198, 186, 165))
        petal = petal.rotate(rnd.uniform(-80, 80), expand=True, resample=Image.Resampling.BICUBIC)
        px = int(rnd.uniform(0.02, 0.7) * w)
        py = int(rnd.uniform(0.06, 0.7) * h)

        shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        sd.ellipse([px + 10, py + 18, px + petal.width + 10, py + petal.height + 18],
                   fill=(92, 60, 50, 60))
        shadow = shadow.filter(ImageFilter.GaussianBlur(w / 70))
        overlay = Image.alpha_composite(overlay, shadow)
        overlay.alpha_composite(petal, (px, py))

    for _ in range(3):
        lw, lh = int(w * 0.22), int(w * 0.1)
        leaf = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
        ld = ImageDraw.Draw(leaf)
        ld.ellipse([0, 0, lw - 1, lh - 1], fill=(122, 138, 112, 120))
        ld.line([(lw * 0.1, lh * 0.5), (lw * 0.9, lh * 0.5)], fill=(94, 110, 88, 90), width=2)
        leaf = leaf.rotate(rnd.uniform(-70, 70), expand=True, resample=Image.Resampling.BICUBIC)
        overlay.alpha_composite(leaf, (int(rnd.uniform(0.06, 0.66) * w), int(rnd.uniform(0.1, 0.68) * h)))

    overlay = overlay.filter(ImageFilter.GaussianBlur(max(2.0, w / 120)))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    img = add_glow(img, (0.4, 0.32), 0.45, (255, 238, 228), 0.28, 2.2)
    return img


# ---------------------------------------------------------------------------
# Typographic cover
# ---------------------------------------------------------------------------

def load_font(paths, size):
    for path in paths:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()


def spaced_text(draw, center_x, baseline_y, text, font, fill, tracking=0):
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = center_x - total / 2
    for ch, width in zip(text, widths):
        draw.text((x, baseline_y), ch, font=font, fill=fill, anchor="ls")
        x += width + tracking


def cover_plate(w, h):
    img = vgrad((w, h), (249, 246, 240), (236, 226, 212))
    img = add_glow(img, (0.3, 0.1), 0.7, (255, 250, 238), 0.45, 2.0)

    draw = ImageDraw.Draw(img)
    aw = h * 0.92
    left = (w - aw) / 2
    top = -h * 0.28
    draw.arc([left, top, left + aw, top + aw], 180, 360, fill=(190, 158, 103), width=max(1, int(h / 500)))
    draw.line([(left, top + aw / 2), (left, h)], fill=(190, 158, 103), width=max(1, int(h / 620)))
    draw.line([(left + aw, top + aw / 2), (left + aw, h)], fill=(190, 158, 103), width=max(1, int(h / 620)))

    didot = [
        "/System/Library/Fonts/Supplemental/Didot.ttc",
        "/System/Library/Fonts/Supplemental/Baskerville.ttc",
    ]
    mono = [
        "/System/Library/Fonts/Menlo.ttc",
        "/System/Library/Fonts/Supplemental/Courier New.ttf",
    ]

    title = load_font(didot, int(h * 0.27))
    subtitle = load_font(didot, int(h * 0.095))
    small = load_font(mono, int(h * 0.028))
    tiny = load_font(mono, int(h * 0.022))

    draw.text((w / 2, h * 0.18), "A DEBUT INVITATION · NO. XVIII", font=small,
              fill=(90, 78, 64), anchor="ms")
    spaced_text(draw, w / 2, h * 0.53, "JANINE", title, INK, tracking=int(w * 0.004))
    spaced_text(draw, w / 2, h * 0.65, "GUTIERREZ", subtitle, (120, 92, 42), tracking=int(w * 0.012))
    draw.text((w / 2, h * 0.78), "TURNING EIGHTEEN", font=small, fill=(90, 78, 64), anchor="ms")
    draw.line([(w * 0.3, h * 0.845), (w * 0.7, h * 0.845)], fill=(150, 126, 92), width=1)
    draw.text((w / 2, h * 0.905), "29 · 12 · 2026      7 COREHOUSE      BALER", font=tiny,
              fill=(110, 94, 76), anchor="ms")

    return img


# ---------------------------------------------------------------------------
# Render everything
# ---------------------------------------------------------------------------

def catmull(points, samples=26):
    """Smooth curve through points (Catmull-Rom)."""
    pts = [points[0]] + list(points) + [points[-1]]
    out = []
    for i in range(len(pts) - 3):
        p0, p1, p2, p3 = pts[i:i + 4]
        for s in range(samples):
            t = s / samples
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t +
                       (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 +
                       (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t +
                       (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 +
                       (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(points[-1])
    return out


def profile_plate(w, h, dark=False, seed=2):
    S = 2
    W, H = w * S, h * S
    if dark:
        img = vgrad((W, H), (48, 37, 30), (19, 15, 13))
        img = add_glow(img, (0.55, 0.4), 0.55, (255, 190, 122), 0.32, 2.0)
    else:
        img = vgrad((W, H), (250, 244, 234), (226, 204, 192))
        img = add_glow(img, (0.33, 0.18), 0.7, (255, 251, 240), 0.55, 2.0)
        tex = silk(w, h, (232, 220, 203), (245, 236, 222), (255, 250, 241), seed=44)
        img = Image.blend(img, tex.resize((W, H), Image.Resampling.LANCZOS), 0.42)

    draw = ImageDraw.Draw(img)
    line = (66, 50, 39) if not dark else (235, 220, 198)
    gold = (172, 128, 52) if not dark else (214, 170, 92)
    lw = max(2, int(W / 360))
    hair_lw = max(2, int(W / 420))

    # floor / back wall line
    draw.line([(0, H * 0.86), (W, H * 0.86)], fill=gold, width=max(1, int(W / 1200)))
    draw.arc([W * 0.16, -H * 0.4, W * 0.84, H * 0.6], 180, 360, fill=gold, width=max(1, int(W / 1000)))

    def pt(x, y):
        return (x * W, y * H)

    # profile: back shoulder -> neck -> chin -> lips -> nose -> forehead -> crown
    profile = [
        pt(0.18, 0.9), pt(0.27, 0.78), pt(0.345, 0.715), pt(0.373, 0.675),
        pt(0.378, 0.62), pt(0.375, 0.565), pt(0.395, 0.53), pt(0.43, 0.512),
        pt(0.447, 0.494), pt(0.449, 0.478), pt(0.443, 0.466), pt(0.452, 0.455),
        pt(0.445, 0.444), pt(0.458, 0.435), pt(0.484, 0.407), pt(0.457, 0.383),
        pt(0.452, 0.35), pt(0.462, 0.318), pt(0.451, 0.275), pt(0.438, 0.225),
        pt(0.4, 0.19), pt(0.34, 0.185),
    ]
    draw.line(catmull(profile), fill=line, width=lw, joint="curve")

    # front shoulder / décolletage
    front = [pt(0.397, 0.678), pt(0.45, 0.705), pt(0.53, 0.73), pt(0.6, 0.79), pt(0.648, 0.9)]
    draw.line(catmull(front), fill=line, width=lw, joint="curve")

    # hair contour + low chignon
    hair = [
        pt(0.4, 0.19), pt(0.34, 0.178), pt(0.29, 0.205), pt(0.272, 0.25),
        pt(0.268, 0.3), pt(0.245, 0.335), pt(0.258, 0.382), pt(0.3, 0.408),
        pt(0.35, 0.425), pt(0.39, 0.455), pt(0.408, 0.5), pt(0.412, 0.55),
        pt(0.405, 0.6),
    ]
    draw.line(catmull(hair), fill=line, width=hair_lw, joint="curve")
    draw.ellipse([W * 0.226, H * 0.318, W * 0.288, H * 0.382], outline=line, width=hair_lw)

    # loose strands
    draw.line(catmull([pt(0.276, 0.24), pt(0.298, 0.32), pt(0.308, 0.4), pt(0.348, 0.462)]),
              fill=line, width=max(1, hair_lw // 2), joint="curve")
    draw.line(catmull([pt(0.312, 0.214), pt(0.35, 0.29), pt(0.365, 0.37)]),
              fill=line, width=max(1, hair_lw // 2), joint="curve")

    # eye, brow, nostril, lips
    draw.arc([W * 0.429, H * 0.298, W * 0.471, H * 0.312], 200, 345, fill=line, width=max(1, lw - 2))
    draw.arc([W * 0.431, H * 0.309, W * 0.466, H * 0.329], 200, 340, fill=line, width=max(2, lw - 1))
    draw.ellipse([W * 0.463, H * 0.399, W * 0.469, H * 0.405], fill=line)
    draw.line([pt(0.452, 0.474), pt(0.468, 0.476)], fill=line, width=max(1, lw - 1))

    # a single star
    sx, sy, sr = W * 0.63, H * 0.24, W * 0.012
    draw.line([(sx - sr, sy), (sx + sr, sy)], fill=gold, width=1)
    draw.line([(sx, sy - sr), (sx, sy + sr)], fill=gold, width=1)

    return img.resize((w, h), Image.Resampling.LANCZOS)


# ---------------------------------------------------------------------------
# Line-art still lifes (roses, jewels)
# ---------------------------------------------------------------------------

def draw_leaf(d, x, y, length, angle, color, width):
    dx = math.cos(angle) * length
    dy = math.sin(angle) * length
    nx = -math.sin(angle) * length * 0.3
    ny = math.cos(angle) * length * 0.3
    pts = [(x, y),
           (x + dx * 0.5 + nx, y + dy * 0.5 + ny),
           (x + dx, y + dy),
           (x + dx * 0.5 - nx, y + dy * 0.5 - ny)]
    d.line(catmull(pts + [(x, y)]), fill=color, width=width, joint="curve")
    d.line([(x, y), (x + dx, y + dy)], fill=color, width=max(1, width // 2))


def draw_rose(d, cx, cy, radius, color, width):
    turns = 3.4
    pts = []
    for i in range(260):
        t = i / 260 * math.pi * turns
        rr = radius * (0.05 + 0.2 * (t / (math.pi * turns)))
        pts.append((cx + math.cos(t) * rr, cy + math.sin(t) * rr * 0.9))
    d.line(pts, fill=color, width=width, joint="curve")

    for ring in range(3):
        ring_pts = []
        ring_r = radius * (0.44 + ring * 0.22)
        for i in range(200):
            a = 2 * math.pi * i / 200
            rr = ring_r * (1 + 0.055 * math.sin(a * 5 + ring * 1.7))
            ring_pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.93))
        d.line(ring_pts, fill=color, width=width, joint="curve")


def rose_line_plate(w, h, seed=7):
    img = silk(w, h, (209, 172, 164), (236, 212, 204), (255, 245, 238), seed=seed)
    wash = vgrad((w, h), (248, 239, 230), (224, 198, 190))
    img = Image.blend(img, wash, 0.55)
    img = add_glow(img, (0.32, 0.22), 0.55, (255, 250, 240), 0.4, 2.0)
    img = add_shade(img, (0.85, 0.88), 0.6, (120, 86, 74), 0.16, 1.7)

    draw = ImageDraw.Draw(img)
    line = (71, 53, 42)
    gold = (176, 132, 58)
    width = max(2, int(w / 430))
    thin = max(1, int(w / 700))

    for cx, cy, r in [(0.35, 0.29, 0.095), (0.64, 0.47, 0.135), (0.41, 0.7, 0.075)]:
        draw_rose(draw, cx * w, cy * h, r * w, line, width)

    stems = [
        [(0.35, 0.375), (0.31, 0.5), (0.27, 0.68), (0.23, 0.94)],
        [(0.64, 0.59), (0.62, 0.72), (0.66, 0.84), (0.71, 0.98)],
        [(0.41, 0.765), (0.45, 0.84), (0.47, 0.92)],
    ]
    for stem in stems:
        draw.line(catmull([(x * w, y * h) for x, y in stem]),
                  fill=line, width=width, joint="curve")

    draw_leaf(draw, 0.3 * w, 0.53 * h, 0.11 * w, -2.2, line, thin)
    draw_leaf(draw, 0.28 * w, 0.66 * h, 0.1 * w, 2.6, line, thin)
    draw_leaf(draw, 0.64 * w, 0.72 * h, 0.12 * w, -2.5, line, thin)
    draw_leaf(draw, 0.67 * w, 0.86 * h, 0.1 * w, 2.3, line, thin)
    draw_leaf(draw, 0.45 * w, 0.85 * h, 0.08 * w, -2.0, line, thin)

    draw.ellipse([0.74 * w, 0.22 * h, 0.752 * w, 0.228 * h], fill=gold)
    draw.line([(0.79 * w, 0.3 * h), (0.81 * w, 0.3 * h)], fill=gold, width=1)
    draw.line([(0.8 * w, 0.29 * h), (0.8 * w, 0.31 * h)], fill=gold, width=1)
    return img


def jewel_line_plate(w, h):
    img = silk(w, h, (196, 166, 128), (231, 214, 188), (255, 249, 235), seed=23)
    wash = vgrad((w, h), (247, 239, 226), (214, 190, 162))
    img = Image.blend(img, wash, 0.5)
    img = add_glow(img, (0.3, 0.2), 0.55, (255, 250, 238), 0.4, 2.0)

    draw = ImageDraw.Draw(img)
    gold = (150, 110, 40)
    dark = (92, 70, 34)
    width = max(2, int(w / 480))
    thin = max(1, int(w / 820))

    chain = []
    for i in range(46):
        t = i / 45
        x = (0.2 + 0.6 * t) * w
        y = (0.26 + math.sin(math.pi * t) * 0.24) * h
        chain.append((x, y))
        draw.ellipse([x - w * 0.006, y - w * 0.006, x + w * 0.006, y + w * 0.006],
                     outline=gold, width=thin)

    px, py = chain[len(chain) // 2]
    draw.line(catmull([(px - w * 0.045, py), (px, py + h * 0.13), (px + w * 0.045, py)]),
              fill=dark, width=width, joint="curve")
    draw.ellipse([px - w * 0.03, py + h * 0.11, px + w * 0.03, py + h * 0.17],
                 outline=gold, width=width)
    draw.line([(px, py + h * 0.11), (px, py + h * 0.17)], fill=gold, width=thin)
    draw.line([(px - w * 0.03, py + h * 0.14), (px + w * 0.03, py + h * 0.14)], fill=gold, width=thin)

    def ring(cx, cy, rx, ry, tilt):
        pts = []
        for i in range(72):
            a = 2 * math.pi * i / 72
            x = math.cos(a) * rx
            y = math.sin(a) * ry
            xr = x * math.cos(tilt) - y * math.sin(tilt)
            yr = x * math.sin(tilt) + y * math.cos(tilt)
            pts.append((cx + xr, cy + yr))
        pts.append(pts[0])
        draw.line(pts, fill=dark, width=width + 1, joint="curve")
        draw.line([(p[0] + w * 0.004, p[1] - h * 0.004) for p in pts], fill=gold,
                  width=max(1, width - 1), joint="curve")

    ring(0.33 * w, 0.76 * h, 0.115 * w, 0.095 * w, -0.24)
    ring(0.53 * w, 0.82 * h, 0.075 * w, 0.06 * w, 0.18)

    dx, dy = 0.33 * w, 0.76 * h - 0.11 * w
    draw.polygon([(dx - w * 0.024, dy), (dx, dy - h * 0.035), (dx + w * 0.024, dy),
                  (dx, dy + h * 0.02)], outline=dark)
    draw.line([(dx, dy - h * 0.035), (dx, dy + h * 0.02)], fill=gold, width=thin)
    draw.line([(dx - w * 0.024, dy), (dx + w * 0.024, dy)], fill=gold, width=thin)

    for i in range(14):
        t = i / 13
        qx = (0.66 + 0.18 * t) * w
        qy = (0.6 + math.sin(math.pi * t) * 0.11) * h
        draw.ellipse([qx - w * 0.012, qy - w * 0.012, qx + w * 0.012, qy + w * 0.012],
                     outline=dark, width=thin)
        draw.ellipse([qx - w * 0.004, qy - w * 0.004, qx + w * 0.004, qy + w * 0.004],
                     outline=gold, width=1)

    for sx, sy in [(0.22, 0.18), (0.79, 0.4), (0.24, 0.55)]:
        draw.line([(sx * w - 8, sy * h), (sx * w + 8, sy * h)], fill=gold, width=1)
        draw.line([(sx * w, sy * h - 8), (sx * w, sy * h + 8)], fill=gold, width=1)

    return img


def main():
    random.seed(18)

    save(finish(profile_plate(900, 1200), grain=0.06, contrast=1.02, vig=0.24),
         "hero-portrait.jpg", 92)

    save(finish(profile_plate(700, 900, dark=True, seed=12), grain=0.06,
                contrast=1.04, vig=0.3, blur=0.3),
         "statement-thumb.jpg", 90)

    save(finish(silk(1200, 1500, (188, 160, 126), (228, 212, 188), (255, 250, 238), seed=21),
                grain=0.08, contrast=1.03, vig=0.3),
         "look-01.jpg", 90)

    save(finish(palm_shadow(1100, 1400), grain=0.07, contrast=1.02, vig=0.28),
         "look-02.jpg", 90)

    save(finish(rose_line_plate(1200, 1200, seed=17), grain=0.06, contrast=1.02, vig=0.24),
         "look-03.jpg", 91)

    save(finish(profile_plate(1200, 1500, seed=33), grain=0.06, contrast=1.02, vig=0.24),
         "look-04.jpg", 91)

    save(finish(profile_plate(1100, 1400, dark=True, seed=27), grain=0.06,
                contrast=1.04, vig=0.34, blur=0.3),
         "look-05.jpg", 91)

    save(finish(window_light(1200, 1500), grain=0.07, contrast=1.02, vig=0.3),
         "look-06.jpg", 90)

    save(finish(rose_line_plate(900, 1125, seed=5), grain=0.06, contrast=1.02, vig=0.24),
         "court-roses.jpg", 91)

    save(finish(candlelight(900, 1125, seed=14), grain=0.08, contrast=1.05, vig=0.42, blur=0.5),
         "court-candles.jpg", 90)

    save(finish(jewel_line_plate(900, 1125), grain=0.06, contrast=1.02, vig=0.24),
         "court-treasures.jpg", 91)

    save(finish(cover_plate(1200, 630), grain=0.06, contrast=1.01, vig=0.18),
         "og-cover.jpg", 92)


if __name__ == "__main__":
    main()
