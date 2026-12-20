"""Veyra brand asset generator.

Builds the Veyra "V" ribbon logo (inspired by the AnymeX logo's flowing italic
letterform) and renders every icon / splash asset the app needs.

Requires: Pillow (`pip install pillow`) and Microsoft Edge (used headless to
rasterise the SVG artwork).

Usage:  py scripts/make_brand_assets.py [repo_root]
"""
import math
import pathlib
import shutil
import subprocess
import sys
import tempfile
from PIL import Image, ImageFilter, ImageChops

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
EDGE_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    shutil.which("msedge") or "",
    shutil.which("chromium") or "",
    shutil.which("chromium-browser") or "",
]
EDGE = next((p for p in EDGE_CANDIDATES if p and pathlib.Path(p).exists()), None)
if EDGE is None:
    raise SystemExit("Microsoft Edge / Chromium not found; needed to rasterise SVG.")

# ---------------------------------------------------------------------------
# Brand colours (kept in sync with lib/constants/branding.dart)
# ---------------------------------------------------------------------------
VIOLET = "#7C5CFF"
BLACK = "#07060B"
TMP = pathlib.Path(tempfile.mkdtemp(prefix="veyra_brand_"))

# ---------------------------------------------------------------------------
# V letterform: a single tapered italic ribbon (rounded top-left, angled cut
# top-right, rounded bottom vertex) drawn in a 1024x1024 design space.
# ---------------------------------------------------------------------------
DESIGN = [
    ((326, 336), (380, 470), (444, 600), (500, 692)),
    ((500, 692), (556, 600), (620, 510), (792, 318)),
]


def _bez(p0, p1, p2, p3, t):
    mt = 1 - t
    return (
        mt**3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t**3 * p3[0],
        mt**3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t**3 * p3[1],
    )


def _deriv(p0, p1, p2, p3, t):
    mt = 1 - t
    return (
        3 * mt * mt * (p1[0] - p0[0]) + 6 * mt * t * (p2[0] - p1[0]) + 3 * t * t * (p3[0] - p2[0]),
        3 * mt * mt * (p1[1] - p0[1]) + 6 * mt * t * (p2[1] - p1[1]) + 3 * t * t * (p3[1] - p2[1]),
    )


def _half_width(t):
    return 42 + 16 * abs(math.cos(math.pi * t)) ** 1.25


def v_polygon(n=48):
    pts = []
    total = len(DESIGN)
    for si, (p0, p1, p2, p3) in enumerate(DESIGN):
        for i in range(n + 1):
            if si > 0 and i == 0:
                continue
            t = i / n
            gt = (si + t) / total
            x, y = _bez(p0, p1, p2, p3, t)
            dx, dy = _deriv(p0, p1, p2, p3, t)
            L = math.hypot(dx, dy) or 1
            pts.append((x, y, _half_width(gt), dx / L, dy / L))
    left, right = [], []
    for x, y, hw, tx, ty in pts:
        nx, ny = -ty, tx
        left.append((x + nx * hw, y + ny * hw))
        right.append((x - nx * hw, y - ny * hw))
    start_cap = []
    x, y, hw, tx, ty = pts[0]
    nx, ny = -ty, tx
    for k in range(1, 14):
        a = math.pi * k / 14
        start_cap.append((x + hw * (-nx * math.cos(a) - tx * math.sin(a)),
                          y + hw * (-ny * math.cos(a) - ty * math.sin(a))))
    poly = left + right[::-1] + start_cap
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    return poly, (min(xs), min(ys), max(xs), max(ys))


_POLY, _BBOX = v_polygon()


def _fmt(pts, scale=1.0, dx=0.0, dy=0.0):
    return " L ".join(f"{x * scale + dx:.1f} {y * scale + dy:.1f}" for x, y in pts)


# Centre the mark inside the 1024 design canvas.
_CX = (_BBOX[0] + _BBOX[2]) / 2
_CY = (_BBOX[1] + _BBOX[3]) / 2
_OFF_X = 512 - _CX
_OFF_Y = 512 - _CY - 4
V_PATH_1024 = "M " + _fmt(_POLY, 1.0, _OFF_X, _OFF_Y) + " Z"

# Compact path for the in-app animated SVG (viewBox 0 0 512 512).
_SMALL_POLY, _ = v_polygon(18)
_OFF5_X = 256 - _CX * 0.5
_OFF5_Y = 256 - _CY * 0.5 - 2
V_PATH_512 = "M " + _fmt(_SMALL_POLY, 0.5, _OFF5_X, _OFF5_Y) + " Z"


def _defs(mark_only=False, mono=False):
    return f"""
  <defs>
    <radialGradient id="bg1" cx="50%" cy="54%" r="64%">
      <stop offset="0" stop-color="#2C1B70"/>
      <stop offset="0.5" stop-color="#140C34"/>
      <stop offset="1" stop-color="#05040A"/>
    </radialGradient>
    <radialGradient id="bg2" cx="86%" cy="10%" r="52%">
      <stop offset="0" stop-color="{VIOLET}" stop-opacity="0.42"/>
      <stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bg3" cx="10%" cy="96%" r="46%">
      <stop offset="0" stop-color="#5B34E8" stop-opacity="0.30"/>
      <stop offset="1" stop-color="#5B34E8" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="g" gradientUnits="userSpaceOnUse" x1="300" y1="285" x2="620" y2="725">
      <stop offset="0" stop-color="#FFFFFF"/>
      <stop offset="0.38" stop-color="#F3EEFF"/>
      <stop offset="0.68" stop-color="#C3AEFF"/>
      <stop offset="1" stop-color="#6B45F5"/>
    </linearGradient>
    <linearGradient id="gw" gradientUnits="userSpaceOnUse" x1="0" y1="280" x2="0" y2="725">
      <stop offset="0" stop-color="#FFFFFF"/>
      <stop offset="1" stop-color="#E9E1FF"/>
    </linearGradient>
    <filter id="glow" x="-45%" y="-45%" width="190%" height="190%">
      <feGaussianBlur stdDeviation="26" result="b"/>
      <feColorMatrix in="b" type="matrix" values="0 0 0 0 0.49  0 0 0 0 0.36  0 0 0 0 1  0 0 0 0.85 0"/>
      <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="soft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="9"/>
    </filter>
    <filter id="wglow" x="-45%" y="-45%" width="190%" height="190%">
      <feGaussianBlur stdDeviation="20" result="b"/>
      <feColorMatrix in="b" type="matrix" values="0 0 0 0 0.55  0 0 0 0 0.42  0 0 0 0 1  0 0 0 0.9 0"/>
      <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="vclip"><path d="{V_PATH_1024}"/></clipPath>
  </defs>"""


def _sheen():
    # Soft silk highlight running along the left arm and a softer one on the right.
    return f"""
  <g clip-path="url(#vclip)">
    <path d="M 352 380 C 396 468 446 570 494 660" fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="16" stroke-linecap="round" filter="url(#soft)"/>
    <path d="M 560 630 C 612 560 668 470 742 382" fill="none" stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="12" stroke-linecap="round" filter="url(#soft)"/>
    <path d="M 470 640 C 500 690 512 704 540 690 C 590 660 640 600 700 520" fill="none" stroke="#3B1DB8" stroke-opacity="0.30" stroke-width="22" filter="url(#soft)"/>
  </g>"""


def icon_svg(bg=True, mark=True, mono=False, mark_only_white=False):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">']
    parts.append(_defs())
    if bg:
        parts.append(f'<rect width="1024" height="1024" fill="url(#bg1)"/>')
        parts.append(f'<rect width="1024" height="1024" fill="url(#bg2)"/>')
        parts.append(f'<rect width="1024" height="1024" fill="url(#bg3)"/>')
    if mark:
        if mark_only_white:
            parts.append(f'<path d="{V_PATH_1024}" fill="#FFFFFF"/>')
        elif mono:
            parts.append(f'<path d="{V_PATH_1024}" fill="#FFFFFF"/>')
        else:
            parts.append(f'<g filter="url(#glow)"><path d="{V_PATH_1024}" fill="url(#g)"/></g>')
            parts.append(_sheen())
    parts.append("</svg>")
    return "".join(parts)


def white_glow_svg():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">'
        + _defs()
        + f'<g filter="url(#wglow)"><path d="{V_PATH_1024}" fill="#FFFFFF"/></g>'
        + "</svg>"
    )


def render_svg(name, svg, transparent=False, size=1024):
    svg_path = TMP / f"{name}.svg"
    png_path = TMP / f"{name}.png"
    svg_path.write_text(svg, encoding="utf-8")
    args = [
        EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        f"--user-data-dir={TMP / 'edge-profile'}",
        f"--window-size={size},{size}", f"--screenshot={png_path}",
    ]
    if transparent:
        args.append("--default-background-color=00000000")
    args.append(svg_path.as_uri())
    subprocess.run(args, capture_output=True, check=True)
    return Image.open(png_path).convert("RGBA" if transparent else "RGB")


def save_png(img, rel, force_rgb=False):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    if force_rgb:
        img = img.convert("RGB")
    img.save(out, optimize=True)
    print("wrote", rel, img.size, img.mode)


def circle_crop(img, radius_frac=0.5):
    img = img.convert("RGBA")
    w, h = img.size
    mask = Image.new("L", (w * 4, h * 4), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(mask)
    d.ellipse((0, 0, w * 4 - 1, h * 4 - 1), fill=255)
    mask = mask.resize((w, h), Image.LANCZOS)
    img.putalpha(mask)
    return img


def rounded_crop(img, radius_frac):
    img = img.convert("RGBA")
    w, h = img.size
    mask = Image.new("L", (w * 4, h * 4), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), radius=int(w * 4 * radius_frac), fill=255)
    mask = mask.resize((w, h), Image.LANCZOS)
    img.putalpha(mask)
    return img


def main():
    icon = render_svg("icon", icon_svg())
    bg = render_svg("bg", icon_svg(mark=False))
    mark_glow = render_svg("mark_glow", icon_svg(bg=False), transparent=True)
    mark_white = render_svg("mark_white", icon_svg(bg=False, mark_only_white=True), transparent=True)
    mark_white_glow = render_svg("mark_white_glow", white_glow_svg(), transparent=True)

    # ---- Root / in-app raster logos -------------------------------------
    save_png(icon, "logo.png", force_rgb=True)
    save_png(icon.resize((512, 512), Image.LANCZOS), "assets/images/logo.png")
    save_png(icon, "assets/images/logo_beta.png")
    save_png(mark_glow, "assets/images/logo_transparent.webp")
    save_png(mark_glow, "assets/images/logo_transparent_beta.png")

    # ---- Android ---------------------------------------------------------
    launcher_sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
    for dpi, s in launcher_sizes.items():
        base = ROOT / "android/app/src/main/res" / f"mipmap-{dpi}"
        save_png(circle_crop(icon.resize((s, s), Image.LANCZOS)), str((base / "ic_launcher.png").relative_to(ROOT)))
        save_png(rounded_crop(icon.resize((s, s), Image.LANCZOS), 0.24), str((base / "ic_rounded_launcher.png").relative_to(ROOT)))
        save_png(rounded_crop(icon.resize((s, s), Image.LANCZOS), 0.28), str((base / "tv_banner.png").relative_to(ROOT)))

        canvas = int(round(s * 2.25))  # 108dp canvas at xxxhdpi = 432
        fg = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
        scale = canvas * 0.72
        m = mark_glow.resize((int(scale), int(scale)), Image.LANCZOS)
        fg.alpha_composite(m, ((canvas - m.width) // 2, (canvas - m.height) // 2))
        save_png(fg, str((base / "ic_launcher_foreground.png").relative_to(ROOT)))

        mono = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
        mw = mark_white.resize((int(scale), int(scale)), Image.LANCZOS)
        mono.alpha_composite(mw, ((canvas - mw.width) // 2, (canvas - mw.height) // 2))
        save_png(mono, str((base / "ic_launcher_monochrome.png").relative_to(ROOT)))
        save_png(bg.resize((canvas, canvas), Image.LANCZOS), str((base / "ic_launcher_background.png").relative_to(ROOT)))

    # Android notification status-bar icon (white silhouette, transparent bg)
    for dpi, s in {"mdpi": 24, "hdpi": 36, "xhdpi": 48, "xxhdpi": 72, "xxxhdpi": 96}.items():
        n = Image.new("RGBA", (s, s), (0, 0, 0, 0))
        w = int(s * 0.8)
        mw = mark_white.resize((w, w), Image.LANCZOS)
        n.alpha_composite(mw, ((s - m.size[0]) // 2, (s - m.size[1]) // 2))
        save_png(n, f"android/app/src/main/res/drawable-{dpi}/ic_stat_anymex.png")

    # ---- iOS -------------------------------------------------------------
    ios_dir = ROOT / "ios/Runner/Assets.xcassets/AppIcon.appiconset"
    for f in sorted(ios_dir.glob("*.png")):
        try:
            with Image.open(f) as cur:
                w, h = cur.size
        except Exception:
            continue
        save_png(icon.resize((w, h), Image.LANCZOS), str(f.relative_to(ROOT)), force_rgb=True)

    # ---- macOS -----------------------------------------------------------
    mac_dir = ROOT / "macos/Runner/Assets.xcassets/AppIcon.appiconset"
    for f in sorted(mac_dir.glob("*.png")):
        try:
            with Image.open(f) as cur:
                w, h = cur.size
        except Exception:
            continue
        save_png(icon.resize((w, h), Image.LANCZOS), str(f.relative_to(ROOT)), force_rgb=True)

    # ---- Windows ---------------------------------------------------------
    ico_targets = ["windows/runner/resources/app_icon.ico", "anymex.ico"]
    for rel in ico_targets:
        out = ROOT / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)] if "resources" in rel else [(32, 32)]
        icon.save(out, format="ICO", sizes=sizes)
        print("wrote", rel, "ICO", sizes)

    # ---- Web ---------------------------------------------------------------
    save_png(icon.resize((16, 16), Image.LANCZOS), "web/favicon.png")
    save_png(icon.resize((192, 192), Image.LANCZOS), "web/icons/Icon-192.png", force_rgb=True)
    save_png(icon.resize((512, 512), Image.LANCZOS), "web/icons/Icon-512.png", force_rgb=True)
    save_png(icon.resize((192, 192), Image.LANCZOS), "web/icons/Icon-maskable-192.png")
    save_png(icon.resize((512, 512), Image.LANCZOS), "web/icons/Icon-maskable-512.png")

    # ---- Fastlane store icon ------------------------------------------------
    fl = ROOT / "fastlane/metadata/android/en-US/images/icon.png"
    if fl.exists():
        with Image.open(fl) as cur:
            w, h = cur.size
        save_png(icon.resize((w, h), Image.LANCZOS), str(fl.relative_to(ROOT)), force_rgb=True)

    # ---- Animated smoke-trace logo (225x225 animated webp + gif) ----------
    make_smoke(mark_white_glow)

    # ---- Emit compact path for the in-app animated logo ---------------------
    (ROOT / "scripts" / "veyra_logo_path.txt").parent.mkdir(parents=True, exist_ok=True)
    (ROOT / "scripts" / "veyra_logo_path.txt").write_text(V_PATH_512, encoding="utf-8")
    print("wrote scripts/veyra_logo_path.txt")
    shutil.rmtree(TMP, ignore_errors=True)


def make_smoke(mark_white_glow):
    size = 225
    frames = 56
    src = mark_white_glow.resize((size, size), Image.LANCZOS)
    r, g, b, a = src.split()
    # tint the white mark with a soft lavender gradient via a violet copy behind
    violet = Image.new("RGBA", (size, size), (150, 120, 255, 0))
    violet.putalpha(a.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * 0.75)))
    sharp = Image.new("RGBA", (size, size), (245, 240, 255, 0))
    sharp.putalpha(a.point(lambda v: int(v * 0.95)))
    base = Image.alpha_composite(violet, sharp)

    out_frames = []
    hold = 8
    sweep = frames - hold
    for i in range(frames):
        if i < sweep:
            t = i / (sweep - 1)
            # reveal from the bottom of the V upward with a soft smoky leading band
            mask = Image.new("L", (size, size), 0)
            px = mask.load()
            band = 0.24
            front = 1.06 - t * 1.30  # normalised y of the reveal front (bottoms-up)
            for y in range(size):
                yn = y / (size - 1)
                v = (yn - (front - band)) / band
                v = 0.0 if v < 0 else (1.0 if v > 1 else v)
                val = int(255 * (v * v * (3 - 2 * v)))
                for x in range(size):
                    px[x, y] = val
            # faint drifting smoke wisps above the front
            smoke = Image.new("L", (size, size), 0)
            from PIL import ImageDraw
            d = ImageDraw.Draw(smoke)
            for k in range(5):
                phase = (t * 2.2 + k * 0.23) % 1.0
                cx = int(size * (0.30 + 0.11 * k + 0.06 * math.sin(t * 6 + k)))
                cy = int(size * (front - band * 0.4) - phase * size * 0.45)
                rr = int(size * (0.11 + 0.04 * k))
                d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=int(70 * (1 - phase) * (0.4 + 0.6 * t)))
            smoke = smoke.filter(ImageFilter.GaussianBlur(14))
            faint = base.copy()
            al = ImageChops.multiply(a, smoke.point(lambda v: int(v * 0.9))).point(lambda v: int(v * 0.35))
            faint.putalpha(al)
            frame = Image.new("RGBA", (size, size), (0, 0, 0, 0))
            frame.alpha_composite(faint)
            visible = base.copy()
            visible.putalpha(ImageChops.multiply(a, mask))
            frame.alpha_composite(visible)
            out_frames.append(frame)
        else:
            out_frames.append(base.copy())

    out_webp = ROOT / "assets/images/logo_smoke.webp"
    out_webp.parent.mkdir(parents=True, exist_ok=True)
    out_frames[0].save(
        out_webp, format="WEBP", save_all=True, append_images=out_frames[1:],
        duration=45, loop=0, quality=82, method=4, minimize_size=True,
    )
    print("wrote assets/images/logo_smoke.webp", out_webp.stat().st_size)

    # GIF (palette, transparent)
    gif_frames = []
    for fr in out_frames:
        alpha = fr.getchannel("A")
        rgb = Image.new("RGB", (size, size), (7, 6, 16))
        rgb.paste(fr.convert("RGB"), mask=alpha)
        pal = rgb.convert("P", palette=Image.ADAPTIVE, colors=255)
        # index 255 = transparent
        pdata = pal.load()
        for y in range(size):
            for x in range(size):
                if alpha.getpixel((x, y)) < 24:
                    pdata[x, y] = 255
        pal.info["transparency"] = 255
        gif_frames.append(pal)
    out_gif = ROOT / "assets/images/logo_smoke.gif"
    gif_frames[0].save(
        out_gif, format="GIF", save_all=True, append_images=gif_frames[1:],
        duration=45, loop=0, disposal=2, transparency=255, optimize=False,
    )
    print("wrote assets/images/logo_smoke.gif", out_gif.stat().st_size)

    # Preview strip for inspection (not written into the repo)
    preview = Image.new("RGB", (size * 3, size), (7, 6, 16))
    for idx, n in enumerate([sweep // 4, sweep // 2, frames - 1]):
        f = out_frames[n]
        preview.paste(f, (idx * size, 0), f)
    preview.save(TMP.parent / "smoke_preview.png")


if __name__ == "__main__":
    main()
