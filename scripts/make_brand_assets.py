"""Veyra brand asset generator.

Regenerates every app icon, splash/logo asset and the inline V path used by
the in-app animated logo from the Veyra SwiftUI app icon
(`assets/brand/veyra_app_icon.png`): the luminous V monogram on a deep
near-black, violet-glow canvas.

Requires: Pillow (`py -m pip install pillow`).

Usage:  py scripts/make_brand_assets.py [repo_root]
"""
import math
import pathlib
import sys
from collections import deque

from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
SRC = ROOT / "assets/brand/veyra_app_icon.png"
DART_LOGO = ROOT / "lib/widgets/anymex_widgets/anymex_animated_logo.dart"


def save_png(img, rel, force_rgb=False):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    if force_rgb:
        img = img.convert("RGB")
    img.save(out, optimize=True)
    print("wrote", rel, img.size, img.mode)


def circle_crop(img):
    img = img.convert("RGBA")
    w, h = img.size
    mask = Image.new("L", (w * 4, h * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, w * 4 - 1, h * 4 - 1), fill=255)
    img.putalpha(mask.resize((w, h), Image.LANCZOS))
    return img


def rounded_crop(img, radius_frac):
    img = img.convert("RGBA")
    w, h = img.size
    mask = Image.new("L", (w * 4, h * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, w * 4 - 1, h * 4 - 1), radius=int(w * 4 * radius_frac), fill=255
    )
    img.putalpha(mask.resize((w, h), Image.LANCZOS))
    return img


def alpha_from_luma(icon, low=55, high=135):
    """Soft alpha ramp: drops the dark canvas, keeps the glowing V + sparkle."""
    gray = icon.convert("L")

    def f(v):
        if v <= low:
            return 0
        if v >= high:
            return 255
        t = (v - low) / (high - low)
        return int(255 * (t * t * (3 - 2 * t)))

    return gray.point(f)


def largest_component_mask(icon, size=512, threshold=150):
    """Binary mask of the brightest connected shape (the V + sparkle)."""
    small = icon.resize((size, size), Image.LANCZOS).convert("L")
    pix = small.load()
    on = bytearray(size * size)
    for y in range(size):
        row = y * size
        for x in range(size):
            if pix[x, y] > threshold:
                on[row + x] = 1

    seen = bytearray(size * size)
    best = []
    for start in range(size * size):
        if not on[start] or seen[start]:
            continue
        comp = []
        q = deque([start])
        seen[start] = 1
        while q:
            i = q.popleft()
            comp.append(i)
            x = i % size
            y = i // size
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < size and 0 <= ny < size:
                    j = ny * size + nx
                    if on[j] and not seen[j]:
                        seen[j] = 1
                        q.append(j)
        if len(comp) > len(best):
            best = comp
    return size, set((i % size, i // size) for i in best)


def mask_to_image(size, pixels, rgb=(255, 255, 255)):
    m = Image.new("L", (size, size), 0)
    px = m.load()
    for (x, y) in pixels:
        px[x, y] = 255
    img = Image.new("RGBA", (size, size), (*rgb, 0))
    img.putalpha(m)
    return img


def trace_outline(pixels):
    """Walks the pixel-edge boundary of the filled shape and returns the biggest loop."""
    edges = {}
    for (x, y) in pixels:
        if (x, y - 1) not in pixels:
            edges.setdefault((x, y), []).append((x + 1, y))
        if (x + 1, y) not in pixels:
            edges.setdefault((x + 1, y), []).append((x + 1, y + 1))
        if (x, y + 1) not in pixels:
            edges.setdefault((x + 1, y + 1), []).append((x, y + 1))
        if (x - 1, y) not in pixels:
            edges.setdefault((x, y + 1), []).append((x, y))

    used = set()
    loops = []
    for start in list(edges.keys()):
        for nxt in list(edges[start]):
            if (start, nxt) in used:
                continue
            loop = [start]
            cur, n = start, nxt
            used.add((cur, n))
            while n != start:
                loop.append(n)
                cur = n
                pick = None
                for o in edges.get(cur, []):
                    if (cur, o) not in used:
                        pick = o
                        break
                if pick is None:
                    break
                used.add((cur, pick))
                n = pick
            loops.append(loop)
    loops.sort(key=len, reverse=True)
    return loops[0] if loops else []


def rdp(points, eps):
    if len(points) < 3:
        return points

    def perp(pt, a, b):
        if a == b:
            return math.hypot(pt[0] - a[0], pt[1] - a[1])
        return abs(
            (b[0] - a[0]) * (a[1] - pt[1]) - (a[0] - pt[0]) * (b[1] - a[1])
        ) / math.hypot(b[0] - a[0], b[1] - a[1])

    dmax, idx = 0, 0
    for i in range(1, len(points) - 1):
        d = perp(points[i], points[0], points[-1])
        if d > dmax:
            dmax, idx = d, i
    if dmax > eps:
        left = rdp(points[: idx + 1], eps)
        right = rdp(points[idx:], eps)
        return left[:-1] + right
    return [points[0], points[-1]]


def simplify_closed(loop, eps=1.4):
    if len(loop) < 6:
        return loop
    far = max(range(len(loop)), key=lambda i: (loop[i][0] - loop[0][0]) ** 2 + (loop[i][1] - loop[0][1]) ** 2)
    a = rdp(loop[: far + 1], eps)
    b = rdp(loop[far:] + [loop[0]], eps)
    return a[:-1] + b[:-1]


def path_from_loop(loop, view=512):
    parts = []
    for i, (x, y) in enumerate(loop):
        sx = x * view / 512.0
        sy = y * view / 512.0
        parts.append(("M" if i == 0 else "L") + f" {sx:.1f} {sy:.1f}")
    return " ".join(parts) + " Z"


def centred(img, canvas, frac):
    out = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    m = img.resize((max(int(canvas * frac), 1), max(int(canvas * frac), 1)), Image.LANCZOS)
    out.alpha_composite(m, ((canvas - m.width) // 2, (canvas - m.height) // 2))
    return out


def make_smoke(mark_white_glow):
    size = 225
    frames = 56
    src = mark_white_glow.resize((size, size), Image.LANCZOS)
    _, _, _, a = src.split()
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
            mask = Image.new("L", (size, size), 0)
            px = mask.load()
            band = 0.24
            front = 1.06 - t * 1.30
            for y in range(size):
                yn = y / (size - 1)
                v = (yn - (front - band)) / band
                v = 0.0 if v < 0 else (1.0 if v > 1 else v)
                val = int(255 * (v * v * (3 - 2 * v)))
                for x in range(size):
                    px[x, y] = val
            smoke = Image.new("L", (size, size), 0)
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

    gif_frames = []
    for fr in out_frames:
        alpha = fr.getchannel("A")
        rgb = Image.new("RGB", (size, size), (7, 6, 16))
        rgb.paste(fr.convert("RGB"), mask=alpha)
        pal = rgb.convert("P", palette=Image.ADAPTIVE, colors=255)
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


def main():
    icon = Image.open(SRC).convert("RGB")
    if icon.size != (1024, 1024):
        icon = icon.resize((1024, 1024), Image.LANCZOS)

    # Transparent luminous V mark (for logo_transparent + adaptive foreground).
    mark = icon.convert("RGBA")
    mark.putalpha(alpha_from_luma(icon))

    # V silhouette (largest bright component) for monochrome icons + tracing.
    mask_size, v_pixels = largest_component_mask(icon, 512, threshold=150)
    silhouette_512 = mask_to_image(mask_size, v_pixels, (255, 255, 255))
    silhouette = silhouette_512.resize((1024, 1024), Image.LANCZOS)

    # ---- Root / in-app raster logos -------------------------------------
    save_png(icon, "logo.png", force_rgb=True)
    save_png(icon.resize((512, 512), Image.LANCZOS), "assets/images/logo.png")
    save_png(icon, "assets/images/logo_beta.png")
    mark.save(ROOT / "assets/images/logo_transparent.webp", format="WEBP", quality=92, method=6)
    print("wrote assets/images/logo_transparent.webp")
    save_png(mark, "assets/images/logo_transparent_beta.png")

    # ---- Android ---------------------------------------------------------
    launcher_sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
    for dpi, s in launcher_sizes.items():
        base = ROOT / "android/app/src/main/res" / f"mipmap-{dpi}"
        resized = icon.resize((s, s), Image.LANCZOS)
        save_png(circle_crop(resized), str((base / "ic_launcher.png").relative_to(ROOT)))
        save_png(rounded_crop(resized, 0.24), str((base / "ic_rounded_launcher.png").relative_to(ROOT)))
        save_png(rounded_crop(resized, 0.28), str((base / "tv_banner.png").relative_to(ROOT)))

        canvas = int(round(s * 2.25))
        # Adaptive icon: the full Veyra icon sits in the safe zone of a #07060B
        # layer; the foreground stays transparent so launchers only mask the art.
        fg = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
        save_png(fg, str((base / "ic_launcher_foreground.png").relative_to(ROOT)))
        save_png(fg, str((base / "tv_banner_adaptive_fore.png").relative_to(ROOT)))

        mono = centred(silhouette, canvas, 0.72)
        save_png(mono, str((base / "ic_launcher_monochrome.png").relative_to(ROOT)))

        bg = Image.new("RGB", (canvas, canvas), (7, 6, 11))
        art_w = int(round(canvas * 0.72))
        art = icon.resize((art_w, art_w), Image.LANCZOS)
        bg.paste(art, ((canvas - art.width) // 2, (canvas - art.height) // 2))
        save_png(bg, str((base / "ic_launcher_background.png").relative_to(ROOT)), force_rgb=True)
        save_png(bg, str((base / "tv_banner_adaptive_back.png").relative_to(ROOT)), force_rgb=True)

    # Android notification status-bar icon (white silhouette, transparent bg)
    for dpi, s in {"mdpi": 24, "hdpi": 36, "xhdpi": 48, "xxhdpi": 72, "xxxhdpi": 96}.items():
        n = centred(silhouette, s, 0.80)
        save_png(n, f"android/app/src/main/res/drawable-{dpi}/ic_stat_anymex.png")

    # ---- iOS -------------------------------------------------------------
    ios_dir = ROOT / "ios/Runner/Assets.xcassets/AppIcon.appiconset"
    for f in sorted(ios_dir.glob("*.png")):
        with Image.open(f) as cur:
            w, h = cur.size
        save_png(icon.resize((w, h), Image.LANCZOS), str(f.relative_to(ROOT)), force_rgb=True)

    # ---- macOS -----------------------------------------------------------
    mac_dir = ROOT / "macos/Runner/Assets.xcassets/AppIcon.appiconset"
    for f in sorted(mac_dir.glob("*.png")):
        with Image.open(f) as cur:
            w, h = cur.size
        save_png(icon.resize((w, h), Image.LANCZOS), str(f.relative_to(ROOT)), force_rgb=True)

    # ---- Windows ---------------------------------------------------------
    for rel in ("windows/runner/resources/app_icon.ico", "anymex.ico"):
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
    make_smoke(silhouette)

    # ---- Traced V path for the in-app animated logo ------------------------
    loop = trace_outline(v_pixels)
    simplified = simplify_closed(loop, eps=1.4)
    path = path_from_loop(simplified, 512)
    (ROOT / "scripts" / "veyra_logo_path.txt").write_text(path, encoding="utf-8")
    print("traced V path:", len(loop), "->", len(simplified), "points")

    dart = DART_LOGO.read_text(encoding="utf-8")
    def _swap(m):
        return 'd="' + path + '"'
    dart_new, count = __import__("re").subn(r'd="M [^"]+ Z"', _swap, dart)
    if count:
        DART_LOGO.write_text(dart_new, encoding="utf-8")
        print("updated inline V path in", DART_LOGO.relative_to(ROOT), f"({count} match)")
    else:
        print("WARNING: inline V path not found in dart widget")


if __name__ == "__main__":
    main()
