"""slinky-spring sound effects -> FILM_DIR/audio/work/sfx_raw.wav (48 kHz stereo)."""
import os
import sys
import numpy as np

from dsp import SR, load_film, t2s, bq, pan, place, write_wav
from sfx import whoosh, stamp_sfx, smooth_noise
from sfx_pet import norm, click, bell


def to_st(c, p=0.0):
    return c if c.ndim == 2 else pan(c, p)


def spring_boing(f0=320.0, f1=640.0, dur=0.42):
    n = t2s(dur)
    t = np.arange(n) / SR
    freq = f0 + (f1 - f0) * (1.0 - np.exp(-t / 0.08))
    y = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t / 0.14)
    y += 0.3 * np.sin(4 * np.pi * np.cumsum(freq) / SR) * np.exp(-t / 0.08)
    return norm(y)


def cash_register():
    c = click(f=2200, tau=0.012, q=1.2, n=0.08, body=0.4, fb=260)
    b1 = bell([(1568, 1.0, 1.0), (3136, 0.5, 0.7)], 0.85, 0.25)
    y = np.zeros(t2s(1.0))
    y[:len(c)] += c * 0.65
    j = t2s(0.09)
    y[j:j + len(b1)] += b1 * 0.9
    return norm(y)


def main(film_dir: str):
    film, tim, cue = load_film(film_dir)
    N = cue["n"]
    pad = N + t2s(1.5)
    E = {e["id"]: float(e["time"]) for e in tim["events"]}
    S = {s["id"]: float(s["start"]) for s in tim["shots"]}

    out = np.zeros((pad, 2))
    out[:N] += to_st(bq(smooth_noise(N, 8.0, 2), "lp", 260) * 0.012)

    if "card_snap" in E:
        place(out, to_st(click(f=2600, tau=0.008, n=0.06, body=0.3, fb=220)), E["card_snap"])
    if "spring_drop" in E:
        place(out, to_st(spring_boing(280, 580, 0.45)), E["spring_drop"])
    if "step_1" in E:
        for k in range(3):
            place(out, to_st(spring_boing(360 + k * 70, 520 + k * 70, 0.22) * 0.7, -0.2 + 0.2 * k), E["step_1"] + k * 0.22)
    if "price_pop" in E:
        place(out, to_st(stamp_sfx() * 0.7), E["price_pop"])
    if "ramp_walk" in E:
        for k in range(4):
            place(out, to_st(spring_boing(400 + k * 40, 620, 0.18) * 0.65, -0.25 + 0.16 * k), E["ramp_walk"] + k * 0.18)
    if "register_1" in E:
        place(out, to_st(cash_register()), E["register_1"])
    if "paper_slap" in E:
        place(out, to_st(stamp_sfx() * 0.85), E["paper_slap"])
    if "tv_chime" in E:
        place(out, to_st(bell([(523.25, 1.0, 1.0), (659.25, 0.7, 0.8)], 0.55, 0.18)), E["tv_chime"])

    for sid in ("S7", "S14", "S15"):
        if sid in S:
            place(out, to_st(whoosh(0.22, 220, 1400) * 0.35), max(0.0, S[sid] - 0.06))

    x = out[:N]
    mx = np.abs(x).max()
    if mx > 1e-9:
        x = x / mx * 0.65
    write_wav(os.path.join(film_dir, "audio", "work", "sfx_raw.wav"), x)
    print(f"sfx_raw.wav {len(x) / SR:.4f}s")


if __name__ == "__main__":
    main(sys.argv[1])
