"""Code-drawn 2D graphics for slinky-spring: steel coil, walking coil, ramp, badges."""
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
CREAM = "#fbf1dd"
STEEL = "#b4bec8"
STEEL_D = "#7a8694"


def _pop(t: float, dur: float = 0.22) -> float:
    return ease_out_back(t / dur) if 0.0 <= t < dur else (1.0 if t >= dur else 0.0)


@cached
def slinky_coil_sprite(walk_phase: int = 0) -> Sprite:
    """Steel Slinky coil: phase 0=stacked coil, 1=arching right, 2=stepped."""
    w, h = 280.0, 260.0
    x0, y0 = -w / 2, -h / 2
    cv = Canvas((x0 - 14, y0 - 14, w + 28, h + 28), scale=3.0, pad=0)
    if walk_phase == 0:
        for k in range(12):
            cy = 70.0 - k * 10.0
            d = f"M-62,{cy}a62,22 0 1,0 124,0a62,22 0 1,0 -124,0"
            svg_path(cv, d, fill=STEEL if k % 2 == 0 else STEEL_D, stroke=INK, w=2.2)
    elif walk_phase == 1:
        for k in range(12):
            ang = k / 11.0
            cx = -60.0 + ang * 120.0
            cy = 60.0 - 95.0 * (4.0 * ang * (1.0 - ang))
            d = f"M{cx-32},{cy}a32,16 0 1,0 64,0a32,16 0 1,0 -64,0"
            svg_path(cv, d, fill=STEEL if k % 2 == 0 else STEEL_D, stroke=INK, w=2.0)
    else:
        for k in range(10):
            cy = 75.0 - k * 9.0
            d = f"M-20,{cy}a56,20 0 1,0 112,0a56,20 0 1,0 -112,0"
            svg_path(cv, d, fill=STEEL if k % 2 == 0 else STEEL_D, stroke=INK, w=2.2)
    return cv.sprite(f"sl_coil_{walk_phase}", (0.0, 0.0))


def slinky_coil(walk_phase: int, x: float, y: float, z: float = 0.0, scale: float = 1.0,
                rot: float = 0.0, t: float = 1.0) -> list[Placed]:
    s = scale * (0.9 + 0.1 * _pop(t, 0.18))
    return [Placed(slinky_coil_sprite(walk_phase), x, y, z, rotation=rot, scale_x=s, scale_y=s, tag="gfx:slinky")]


@cached
def ramp_sprite() -> Sprite:
    w, h = 420.0, 180.0
    x0, y0 = -w / 2, -h / 2
    cv = Canvas((x0 - 12, y0 - 12, w + 24, h + 24), scale=3.0, pad=0)
    d = "M-190,-50 L190,55 L190,80 L-190,-25 Z"
    svg_path(cv, d, fill="#c48a54", stroke=INK, w=W_OUT)
    return cv.sprite("sl_ramp", (0.0, 0.0))


def ramp(x: float, y: float, z: float = 0.0, scale: float = 1.0) -> list[Placed]:
    return [Placed(ramp_sprite(), x, y, z, scale_x=scale, scale_y=scale, tag="gfx:ramp")]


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
    return cv.sprite(f"sl_badge_{label}_{sub}_{bg}", (0.0, 0.0))


def badge(label: str, sub: str, x: float, y: float, z: float = 0.0, scale: float = 1.0,
          rot: float = 0.0, t: float = 1.0, bg: str = YELLOW, fg: str = INK) -> list[Placed]:
    if t < 0:
        return []
    s = scale * (0.45 + 0.55 * _pop(t, 0.2))
    return [Placed(badge_sprite(label, sub, bg, fg), x, y, z, rotation=rot,
                   scale_x=s, scale_y=s, opacity=clamp01(t / 0.06 + 0.35), tag="gfx:badge")]
