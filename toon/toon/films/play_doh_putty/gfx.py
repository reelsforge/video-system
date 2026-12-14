"""Code-drawn 2D graphics for play-doh-putty: yellow Play-Doh tub, grey putty, colorful sculpted blobs, badges."""
from __future__ import annotations

from toon.core import Placed, Sprite
from toon.draw.svg import Canvas
from toon.films.pet_rock.props_kit import (
    cached,
    clamp01,
    ease_out_back,
    fit_size,
    rrect_d,
    svg_path,
    text_d,
)

INK = "#331709"
W_OUT = 3.4
YELLOW = "#ffe21a"
RED = "#cd2f27"
BLUE = "#1c7ed6"
GREY = "#8d9299"


def _pop(t: float, dur: float = 0.22) -> float:
    return ease_out_back(t / dur) if 0.0 <= t < dur else (1.0 if t >= dur else 0.0)


@cached
def tub_sprite(color: str = YELLOW, label: str = "PLAY-DOH", lid: str = RED) -> Sprite:
    w, h = 220.0, 240.0
    x0, y0 = -w / 2, -h / 2
    cv = Canvas((x0 - 12, y0 - 12, w + 24, h + 24), scale=3.0, pad=0)
    with cv.group("translate(5,7)"):
        svg_path(cv, "M-75,-50 L75,-50 L60,90 L-60,90 Z", fill=INK, opacity=0.22)
    svg_path(cv, "M-75,-50 L75,-50 L60,90 L-60,90 Z", fill=color, stroke=INK, w=W_OUT)
    svg_path(cv, rrect_d(-84, -76, 84, -46, 8), fill=lid, stroke=INK, w=W_OUT)
    svg_path(cv, rrect_d(-56, -24, 56, 44, 8), fill="#ffffff", stroke=INK, w=2.4)
    sz = min(22.0, fit_size(label, "rounded", 98.0, 22.0))
    d1, _ = text_d(label, "rounded", sz, 0.0, 10.0)
    svg_path(cv, d1, fill=RED if color == YELLOW else INK)
    return cv.sprite(f"pd_tub_{color}_{label}_{lid}", (0.0, 0.0))


def tub(x: float, y: float, z: float = 0.0, scale: float = 1.0, rot: float = 0.0,
        color: str = YELLOW, label: str = "PLAY-DOH", lid: str = RED, t: float = 1.0) -> list[Placed]:
    s = scale * (0.55 + 0.45 * _pop(t, 0.2))
    return [Placed(tub_sprite(color, label, lid), x, y, z, rotation=rot, scale_x=s, scale_y=s, tag="gfx:tub")]


@cached
def putty_lump_sprite(color: str = GREY) -> Sprite:
    cv = Canvas((-120, -90, 240, 180), scale=3.0, pad=0)
    d = "M-85,35 C-90,-25 -40,-60 10,-55 C60,-50 90,-15 80,35 C70,65 -70,65 -85,35 Z"
    svg_path(cv, d, fill=color, stroke=INK, w=W_OUT)
    return cv.sprite(f"pd_lump_{color}", (0.0, 0.0))


def putty_lump(x: float, y: float, z: float = 0.0, scale: float = 1.0, color: str = GREY, t: float = 1.0) -> list[Placed]:
    s = scale * (0.6 + 0.4 * _pop(t, 0.2))
    return [Placed(putty_lump_sprite(color), x, y, z, scale_x=s, scale_y=s, tag="gfx:lump")]


@cached
def badge_sprite(label: str, sub: str = "", bg: str = YELLOW, fg: str = INK) -> Sprite:
    w, h = 300.0, 110.0 if not sub else 138.0
    x0, y0 = -w / 2, -h / 2
    cv = Canvas((x0 - 12, y0 - 12, w + 24, h + 24), scale=3.0, pad=0)
    with cv.group("translate(5,6)"):
        svg_path(cv, rrect_d(x0, y0, x0 + w, y0 + h, 10), fill=INK, opacity=0.28)
    svg_path(cv, rrect_d(x0, y0, x0 + w, y0 + h, 10), fill=bg, stroke=INK, w=W_OUT)
    svg_path(cv, rrect_d(x0 + 8, y0 + 8, x0 + w - 8, y0 + h - 8, 6), stroke=INK, w=1.6)
    sz = min(46.0, fit_size(label, "rounded", w - 36.0, 46.0))
    d1, _ = text_d(label, "rounded", sz, 0.0, -14.0 if sub else 0.0)
    svg_path(cv, d1, fill=fg)
    if sub:
        sz2 = min(22.0, fit_size(sub, "futura_bold", w - 36.0, 22.0))
        d2, _ = text_d(sub, "futura_bold", sz2, 0.0, 28.0)
        svg_path(cv, d2, fill=fg)
    return cv.sprite(f"pd_badge_{label}_{sub}_{bg}", (0.0, 0.0))


def badge(label: str, sub: str, x: float, y: float, z: float = 0.0, scale: float = 1.0,
          rot: float = 0.0, t: float = 1.0, bg: str = YELLOW, fg: str = INK) -> list[Placed]:
    if t < 0:
        return []
    s = scale * (0.45 + 0.55 * _pop(t, 0.2))
    return [Placed(badge_sprite(label, sub, bg, fg), x, y, z, rotation=rot,
                   scale_x=s, scale_y=s, opacity=clamp01(t / 0.06 + 0.35), tag="gfx:badge")]
