"""Code-drawn 2D graphics for post-it-note: canary-yellow sticky note (flat & peeling), glue bottle, badges."""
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
CANARY = "#fff04d"
CANARY_D = "#e6d225"
YELLOW = "#ffe21a"


def _pop(t: float, dur: float = 0.22) -> float:
    return ease_out_back(t / dur) if 0.0 <= t < dur else (1.0 if t >= dur else 0.0)


@cached
def sticky_note_sprite(text: str = "NOTE", peeled: bool = False) -> Sprite:
    w, h = 240.0, 240.0
    x0, y0 = -w / 2, -h / 2
    cv = Canvas((x0 - 14, y0 - 14, w + 28, h + 28), scale=3.0, pad=0)
    with cv.group("translate(6,8)"):
        svg_path(cv, rrect_d(x0, y0, x0 + w, y0 + h, 4), fill=INK, opacity=0.22)
    if peeled:
        d = f"M{x0},{y0} H{x0+w} V{y0+h-50} L{x0+w-50},{y0+h} H{x0} Z"
        svg_path(cv, d, fill=CANARY, stroke=INK, w=W_OUT)
        d_curl = f"M{x0+w-50},{y0+h} L{x0+w},{y0+h-50} L{x0+w-50},{y0+h-50} Z"
        svg_path(cv, d_curl, fill=CANARY_D, stroke=INK, w=2.4)
    else:
        svg_path(cv, rrect_d(x0, y0, x0 + w, y0 + h, 4), fill=CANARY, stroke=INK, w=W_OUT)
    svg_path(cv, rrect_d(x0 + 2, y0 + 2, x0 + w - 2, y0 + 30, 2), fill=CANARY_D, opacity=0.55)
    if text:
        sz = min(40.0, fit_size(text, "typewriter_bold", w - 40.0, 40.0))
        d1, _ = text_d(text, "typewriter_bold", sz, 0.0, 10.0)
        svg_path(cv, d1, fill=INK)
    return cv.sprite(f"pi_note_{text}_{int(peeled)}", (0.0, 0.0))


def sticky_note(text: str = "NOTE", x: float = 0.0, y: float = 0.0, z: float = 0.0,
                scale: float = 1.0, rot: float = 0.0, peeled: bool = False, t: float = 1.0) -> list[Placed]:
    s = scale * (0.55 + 0.45 * _pop(t, 0.2))
    return [Placed(sticky_note_sprite(text, peeled), x, y, z, rotation=rot, scale_x=s, scale_y=s, tag="gfx:note")]


@cached
def glue_bottle_sprite() -> Sprite:
    cv = Canvas((-90, -140, 180, 280), scale=3.0, pad=0)
    svg_path(cv, rrect_d(-54, -40, 54, 110, 14), fill="#fbf1dd", stroke=INK, w=W_OUT)
    svg_path(cv, "M-18,-40 L0,-115 L18,-40 Z", fill="#f76707", stroke=INK, w=W_OUT)
    svg_path(cv, rrect_d(-42, 0, 42, 70, 6), fill="#cd2f27", stroke=INK, w=2.2)
    d1, _ = text_d("GLUE", "futura_bold", 22.0, 0.0, 35.0)
    svg_path(cv, d1, fill="#ffffff")
    return cv.sprite("pi_glue", (0.0, 0.0))


def glue_bottle(x: float, y: float, z: float = 0.0, scale: float = 1.0, rot: float = 0.0, t: float = 1.0) -> list[Placed]:
    s = scale * (0.6 + 0.4 * _pop(t, 0.2))
    return [Placed(glue_bottle_sprite(), x, y, z, rotation=rot, scale_x=s, scale_y=s, tag="gfx:glue")]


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
    return cv.sprite(f"pi_badge_{label}_{sub}_{bg}", (0.0, 0.0))


def badge(label: str, sub: str, x: float, y: float, z: float = 0.0, scale: float = 1.0,
          rot: float = 0.0, t: float = 1.0, bg: str = YELLOW, fg: str = INK) -> list[Placed]:
    if t < 0:
        return []
    s = scale * (0.45 + 0.55 * _pop(t, 0.2))
    return [Placed(badge_sprite(label, sub, bg, fg), x, y, z, rotation=rot,
                   scale_x=s, scale_y=s, opacity=clamp01(t / 0.06 + 0.35), tag="gfx:badge")]
