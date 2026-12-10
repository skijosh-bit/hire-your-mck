"""Design tokens: one place for theme colors, fonts, grid and type scale.

Colors and fonts: templates/themes.json (mirrors the Figma "Theme" collection).
Grid: Figma sample slide, 1280 x 720 px = 13.333 x 7.5 in (96 px per inch).
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEMES_PATH = os.path.join(ROOT, "templates", "themes.json")

PX = 1 / 96  # inches per Figma px

# Shared neutrals and semantic colors (Figma "Slide color").
NEUTRALS = {
    "text": "#2E3A44",
    "muted": "#6A7682",
    "gray_light": "#E3E6E9",
    "gray_mid": "#B8C1C8",
    "gray_dark": "#55636E",
    "rule": "#D5DBDF",
    "placeholder": "#9AA5AE",
    "panel": "#F1F3F4",
    "good": "#2E7D4F",
    "caution": "#D99A00",
    "caution_bg": "#FFF4D6",
    "caution_ink": "#7A5200",
    "alert": "#B4432C",
    "white": "#FFFFFF",
}

# Grid in inches. v2 density (2026-11-05), matched to 2020+ public decks:
# side margin 4.5% of width, content down to 91% of height, body 14 pt, title 25 pt.
GRID = {
    "slide_w": 13.333,
    "slide_h": 7.5,
    "margin": 58 * PX,
    "tracker_top": 24 * PX,
    "title_top": 50 * PX,
    "title_w": 1080 * PX,
    "title_h": 80 * PX,
    "unit_top": 136 * PX,
    "unit_h": 22 * PX,
    "content_top": 170 * PX,
    "content_bottom": 656 * PX,
    "gap": 22 * PX,
    "sidebar_w": 392 * PX,
    "sowhat_h": 50 * PX,
    "source_top": 684 * PX,
    "line_h": 16 * PX,
}

# Type scale in pt (Figma px * 0.75).
SIZES = {
    "title": 25,
    "cover_title": 38,
    "unit": 12,
    "tracker": 10,
    "header": 15,
    "body": 14,
    "label": 12,
    "small": 11,
    "source": 9,
    "sowhat": 15,
    "takeaway": 17,
    "big_number": 46,
    "kpi": 48,
}


def load_themes():
    with open(THEMES_PATH, encoding="utf-8") as f:
        return json.load(f)


def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02X}" for v in rgb)


def luminance(h):
    """WCAG relative luminance of a #RRGGBB colour."""
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
    r, g, b = (f(v / 255) for v in _rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b="#FFFFFF"):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def mix(a, b, share_b):
    """a blended toward b by share_b (0 = a, 1 = b)."""
    return _hex(x + (y - x) * share_b for x, y in zip(_rgb(a), _rgb(b)))


def darken_to(h, ratio):
    """The colour, darkened in small steps toward black until it reads at `ratio`:1 on white (unchanged if it already does)."""
    out = h.upper()
    for i in range(1, 41):
        if contrast(out) >= ratio:
            break
        out = mix(h, "#000000", i * 0.025)
    return out


def brand_tokens(tok, brand):
    """Lay the client's colours over a theme (meta.brand, K-07). Titles and dark fills take the primary, highlights and
    big numbers the accent; both are darkened until they read on white (4.5:1 for text, 3:1 for bars). Other bars and
    the sidebar become light tints of the primary, so the deck reads as the client's. Shared neutrals stay."""
    p = darken_to(brand["primary"], 4.5)
    a = darken_to(brand.get("accent") or brand["primary"], 3.0)
    tok.update({
        "title": p, "primary": p, "highlight": a, "big_number": a,
        "other_bars": mix(mix(p, "#9AA5AE", 0.6), "#FFFFFF", 0.35),
    })
    if tok["dark_sidebar"]:
        tok.update({"sidebar": p, "sidebar_text": "#FFFFFF"})
    else:
        tok.update({"sidebar": mix(p, "#FFFFFF", 0.92), "sidebar_text": p})
    tok["brand"] = brand.get("name") or "client"
    tok["brand_adjusted"] = [r for r, c in (("primary", brand["primary"]), ("accent", brand.get("accent")))
                             if c and c.upper() != {"primary": p, "accent": a}[r]]
    return tok


def resolve(theme=None, font_pair=None, brand=None):
    """Return a flat token dict for one theme (+ optional font-pair override and client colours)."""
    data = load_themes()
    key = theme if theme in data["themes"] else data["default_theme"]
    t = data["themes"][key]
    pair_key = font_pair if font_pair in data["font_pairs"] else (t.get("font_pair") or data["default_font_pair"])
    pair = data["font_pairs"][pair_key]
    tok = dict(NEUTRALS)
    tok.update({k: v for k, v in t.items() if isinstance(v, str) and v.startswith("#")})
    tok.update({
        "theme": key,
        "font_pair": pair_key,
        "font_title": pair["title"],
        "font_body": pair["body"],
        "bar_radius": t.get("bar_corner_radius_pt", 0),
        "dark_sidebar": t["sidebar_text"].upper() == "#FFFFFF",
    })
    if brand and brand.get("primary"):
        brand_tokens(tok, brand)
    return tok
