#!/usr/bin/env python3
# Kabayan branding asset generator - tumatakbo sa mini PC (python3 + PIL lang).
# Gumagawa ng: wallpaper PNG, logo PNG, SVG sources, plymouth logo copy, previews.
# Ang SVG at PNG ay galing sa IISANG geometry, kaya magkapareho ang disenyo.
import math, os, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BRAND = os.path.expanduser("~/trinity-ubuntu/branding")
os.makedirs(os.path.join(BRAND, "plymouth", "kabayan"), exist_ok=True)
os.makedirs(os.path.join(BRAND, "preview"), exist_ok=True)

# ---------------------------------------------------------------- palette
AUB_TOP    = (56, 16, 43)      # deep aubergine, itaas
AUB_MID    = (44, 0, 30)       # Ubuntu aubergine #2C001E
AUB_BOT    = (21, 3, 16)       # halos itim na aubergine, ibaba
GOLD_HI    = (255, 224, 102)   # gold gradient, itaas
GOLD_LO    = (245, 158, 11)    # gold gradient, ibaba
GOLD_LINE  = (217, 164, 65)
CREAM      = (255, 246, 229)   # wordmark
SUBTLE     = (217, 192, 138)   # subtitle gold-tan
MUTED      = (150, 124, 160)   # maliit na text sa ibaba

UBUNTU_TTF = "/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf"
DEJAVU_B   = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
DEJAVU     = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(size, weight=700):
    """Ubuntu variable font kung kaya, DejaVu kung hindi."""
    try:
        f = ImageFont.truetype(UBUNTU_TTF, size)
        try:
            f.set_variation_by_axes([100, weight])
        except Exception:
            pass
        return f
    except Exception:
        return ImageFont.truetype(DEJAVU_B if weight >= 600 else DEJAVU, size)

# ---------------------------------------------------------------- helpers
def vgrad(w, h, top, mid, bot):
    """Vertical gradient na 3 stops."""
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        if t < 0.5:
            k = t / 0.5
            c = tuple(int(top[i] + (mid[i] - top[i]) * k) for i in range(3))
        else:
            k = (t - 0.5) / 0.5
            c = tuple(int(mid[i] + (bot[i] - mid[i]) * k) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    return img

def sun_points(cx, cy, disc_r, ray_len, ray_halfw):
    """8 rays ng araw ng Pilipinas: list ng polygons + disc info.
    Isang ray ang nakaturo sa itaas (-90 deg)."""
    polys = []
    for i in range(8):
        a = math.radians(-90 + i * 45)
        ux, uy = math.cos(a), math.sin(a)          # unit vector palabas
        px, py = -uy, ux                            # perpendicular
        base_d = disc_r * 0.90
        bx, by = cx + ux * base_d, cy + uy * base_d
        tip = (cx + ux * (disc_r + ray_len), cy + uy * (disc_r + ray_len))
        bl = (bx + px * ray_halfw, by + py * ray_halfw)
        br = (bx - px * ray_halfw, by - py * ray_halfw)
        polys.append([bl, tip, br])
    return polys

def gold_sun(size_wh, cx, cy, disc_r, ray_len, ray_halfw):
    """Gumuhit ng araw sa transparent layer, gold gradient na naka-mask sa hugis."""
    w, h = size_wh
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    for poly in sun_points(cx, cy, disc_r, ray_len, ray_halfw):
        md.polygon(poly, fill=255)
    md.ellipse([cx - disc_r, cy - disc_r, cx + disc_r, cy + disc_r], fill=255)
    grad = vgrad(w, h, GOLD_HI, (252, 209, 22), GOLD_LO)
    sun = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sun.paste(grad, (0, 0), mask)
    # manipis na ring sa loob ng disc (detalye, hindi maingay)
    rd = ImageDraw.Draw(sun)
    r2 = disc_r * 0.72
    rd.ellipse([cx - r2, cy - r2, cx + r2, cy + r2],
               outline=(184, 110, 10, 255), width=max(3, int(disc_r * 0.045)))
    return sun

def tracked_width(draw, text, fnt, tracking):
    w = 0.0
    for ch in text:
        w += draw.textlength(ch, font=fnt) + tracking
    return w - tracking

def draw_tracked(draw, cx, y, text, fnt, tracking, fill):
    x = cx - tracked_width(draw, text, fnt, tracking) / 2
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill, anchor="la")
        x += draw.textlength(ch, font=fnt) + tracking

def svg_sun_group(cx, cy, disc_r, ray_len, ray_halfw, indent="  "):
    parts = []
    for poly in sun_points(cx, cy, disc_r, ray_len, ray_halfw):
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in poly)
        parts.append(f'{indent}<polygon points="{pts}" fill="url(#gold)"/>')
    parts.append(f'{indent}<circle cx="{cx}" cy="{cy}" r="{disc_r}" fill="url(#gold)"/>')
    parts.append(f'{indent}<circle cx="{cx}" cy="{cy}" r="{disc_r*0.72:.1f}" '
                 f'fill="none" stroke="#B86E0A" stroke-width="{disc_r*0.045:.1f}"/>')
    return "\n".join(parts)

GOLD_DEF = """    <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFE066"/>
      <stop offset="0.55" stop-color="#FCD116"/>
      <stop offset="1" stop-color="#F59E0B"/>
    </linearGradient>"""

# ================================================================ WALLPAPER
S = 3                      # supersample para makinis
W, H = 1920 * S, 1080 * S
wp = vgrad(W, H, AUB_TOP, AUB_MID, AUB_BOT).convert("RGBA")

# soft gold glow sa likod ng araw
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gx, gy, gr = 960 * S, 385 * S, 330 * S
gd.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(252, 190, 40, 90))
glow = glow.filter(ImageFilter.GaussianBlur(120 * S // 2))
wp = Image.alpha_composite(wp, glow)

# araw
sun = gold_sun((W, H), 960 * S, 385 * S, 118 * S, 108 * S, 20 * S)
wp = Image.alpha_composite(wp, sun)

d = ImageDraw.Draw(wp)
# KABAYAN
f_title = font(122 * S, 700)
draw_tracked(d, 960 * S, 596 * S, "KABAYAN", f_title, 30 * S, CREAM + (255,))
# gold line
lw = 230 * S
d.rectangle([960 * S - lw // 2, 770 * S, 960 * S + lw // 2, 770 * S + 4 * S],
            fill=GOLD_LINE + (255,))
# subtitle
f_sub = font(41 * S, 500)
draw_tracked(d, 960 * S, 800 * S, "Custom Ubuntu para sa Kababayan",
             f_sub, 5 * S, SUBTLE + (255,))
# maliit na base note
f_small = font(23 * S, 400)
draw_tracked(d, 960 * S, 1006 * S, "based on Ubuntu 26.04 LTS",
             f_small, 3 * S, MUTED + (255,))

wp = wp.convert("RGB").resize((1920, 1080), Image.LANCZOS)
wp_path = os.path.join(BRAND, "kabayan-wallpaper.png")
wp.save(wp_path, optimize=True)
print("wallpaper:", wp_path, os.path.getsize(wp_path))

# wallpaper SVG source (iisang geometry, 1x coords)
svg_wp = f"""<?xml version="1.0" encoding="UTF-8"?>
<!-- Kabayan wallpaper - source. Ang PNG render ay galing sa gen-assets.py (PIL),
     iisang geometry ang gamit ng dalawa. -->
<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#38102B"/>
      <stop offset="0.5" stop-color="#2C001E"/>
      <stop offset="1" stop-color="#150310"/>
    </linearGradient>
{GOLD_DEF}
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#FCBE28" stop-opacity="0.35"/>
      <stop offset="1" stop-color="#FCBE28" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="1920" height="1080" fill="url(#bg)"/>
  <circle cx="960" cy="385" r="330" fill="url(#glow)"/>
{svg_sun_group(960, 385, 118, 108, 20)}
  <text x="960" y="700" text-anchor="middle" font-family="Ubuntu, 'DejaVu Sans', sans-serif"
        font-weight="700" font-size="122" letter-spacing="30" fill="#FFF6E5">KABAYAN</text>
  <rect x="845" y="770" width="230" height="4" fill="#D9A441"/>
  <text x="960" y="845" text-anchor="middle" font-family="Ubuntu, 'DejaVu Sans', sans-serif"
        font-weight="500" font-size="41" letter-spacing="5" fill="#D9C08A">Custom Ubuntu para sa Kababayan</text>
  <text x="960" y="1035" text-anchor="middle" font-family="Ubuntu, 'DejaVu Sans', sans-serif"
        font-size="23" letter-spacing="3" fill="#967CA0">based on Ubuntu 26.04 LTS</text>
</svg>
"""
with open(os.path.join(BRAND, "kabayan-wallpaper.svg"), "w") as fh:
    fh.write(svg_wp)
print("wallpaper svg written")

# ================================================================ LOGO
LS = 3
LW, LH = 960 * LS, 620 * LS
logo = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
sun_l = gold_sun((LW, LH), 480 * LS, 205 * LS, 92 * LS, 84 * LS, 16 * LS)
logo = Image.alpha_composite(logo, sun_l)
dl = ImageDraw.Draw(logo)
f_logo = font(118 * LS, 700)
draw_tracked(dl, 480 * LS, 388 * LS, "KABAYAN", f_logo, 22 * LS, CREAM + (255,))
lw2 = 180 * LS
dl.rectangle([480 * LS - lw2 // 2, 545 * LS, 480 * LS + lw2 // 2, 545 * LS + 4 * LS],
             fill=GOLD_LINE + (255,))
logo = logo.resize((960, 620), Image.LANCZOS)
logo_path = os.path.join(BRAND, "kabayan-logo.png")
logo.save(logo_path, optimize=True)
print("logo:", logo_path, os.path.getsize(logo_path))

# kopya para sa plymouth theme
ply_logo = os.path.join(BRAND, "plymouth", "kabayan", "kabayan-logo.png")
shutil.copyfile(logo_path, ply_logo)
print("plymouth logo:", ply_logo)

svg_logo = f"""<?xml version="1.0" encoding="UTF-8"?>
<!-- Kabayan logo lockup - source. Transparent background, para sa dark na ibabaw. -->
<svg xmlns="http://www.w3.org/2000/svg" width="960" height="620" viewBox="0 0 960 620">
  <defs>
{GOLD_DEF}
  </defs>
{svg_sun_group(480, 205, 92, 84, 16)}
  <text x="480" y="490" text-anchor="middle" font-family="Ubuntu, 'DejaVu Sans', sans-serif"
        font-weight="700" font-size="118" letter-spacing="22" fill="#FFF6E5">KABAYAN</text>
  <rect x="390" y="545" width="180" height="4" fill="#D9A441"/>
</svg>
"""
with open(os.path.join(BRAND, "kabayan-logo.svg"), "w") as fh:
    fh.write(svg_logo)
print("logo svg written")

# ================================================================ PREVIEWS
# (a) wallpaper preview
pv = wp.resize((960, 540), Image.LANCZOS)
pv_path = os.path.join(BRAND, "preview", "wallpaper-preview.jpg")
pv.save(pv_path, quality=82)
print("preview wallpaper:", pv_path, os.path.getsize(pv_path))

# (b) login screen mock - GDM style: malinis na aubergine bg (hindi ang buong
# wallpaper, para hindi magsalpukan ang greeter UI at ang wordmark ng wallpaper),
# orasan, user circle, password box, maliit na logo sa ibaba.
MW, MH = 1280, 720
mock = vgrad(MW, MH, AUB_TOP, AUB_MID, AUB_BOT).convert("RGBA")
glow2 = Image.new("RGBA", (MW, MH), (0, 0, 0, 0))
g2 = ImageDraw.Draw(glow2)
g2.ellipse([cx_ := MW // 2 - 260, 60, MW // 2 + 260, 580], fill=(252, 190, 40, 46))
glow2 = glow2.filter(ImageFilter.GaussianBlur(90))
mock = Image.alpha_composite(mock, glow2)
dark = Image.new("RGBA", (MW, MH), (10, 0, 8, 50))     # greeter dim
mock = Image.alpha_composite(mock, dark)
dm = ImageDraw.Draw(mock)
cx = MW // 2
# orasan
f_clock = font(64, 300)
s = "09:41"; wclock = dm.textlength(s, font=f_clock)
dm.text((cx - wclock / 2, 40), s, font=f_clock, fill=(255, 255, 255, 255))
f_date = font(24, 400)
s2 = "Tuesday 22 December"; wdate = dm.textlength(s2, font=f_date)
dm.text((cx - wdate / 2, 118), s2, font=f_date, fill=(235, 225, 240, 255))
# user circle na may silhouette
av_cy, av_r = 252, 54
dm.ellipse([cx - av_r, av_cy - av_r, cx + av_r, av_cy + av_r], fill=(74, 37, 69, 255))
dm.ellipse([cx - 17, av_cy - 30, cx + 17, av_cy + 4], fill=(216, 196, 224, 255))       # ulo
dm.pieslice([cx - 32, av_cy + 8, cx + 32, av_cy + 62], 180, 360, fill=(216, 196, 224, 255))  # balikat
# pangalan
f_name = font(30, 500)
s3 = "kabayan"; wname = dm.textlength(s3, font=f_name)
dm.text((cx - wname / 2, av_cy + av_r + 14), s3, font=f_name, fill=(255, 255, 255, 255))
# password box
bw, bh, by = 320, 46, 396
dm.rounded_rectangle([cx - bw // 2, by, cx + bw // 2, by + bh], radius=8,
                     fill=(0, 0, 0, 110), outline=(255, 255, 255, 140), width=1)
f_dots = font(26, 400)
dm.text((cx - bw // 2 + 16, by + 8), "••••••••", font=f_dots, fill=(255, 255, 255, 230))
# bilog na chevron button (polygon, hindi font glyph - iwas tofu)
bx = cx + bw // 2 - 22
dm.ellipse([bx - 15, by + 8, bx + 15, by + 38], fill=(0, 0, 0, 90))
dm.polygon([(bx - 4, by + 16), (bx + 5, by + 23), (bx - 4, by + 30)],
           fill=(255, 255, 255, 255))
# maliit na logo sa ibaba (watermark style)
small_logo = logo.resize((250, int(250 * logo.height / logo.width)), Image.LANCZOS)
mock.alpha_composite(small_logo, (cx - 125, MH - 178))
mock = mock.convert("RGB")
mock_path = os.path.join(BRAND, "preview", "login-preview.jpg")
mock.save(mock_path, quality=82)
print("preview login:", mock_path, os.path.getsize(mock_path))
print("DONE")
