"""post-it-note sound effects -> FILM_DIR/audio/work/sfx_raw.wav (48 kHz stereo)."""
import os
import sys
import numpy as np

from dsp import SR, load_film, t2s, bq, pan, place, write_wav
from sfx import whoosh, stamp_sfx, smooth_noise
from sfx_pet import norm, click, bell


def to_st(c, p=0.0):
    return c if c.ndim == 2 else pan(c, p)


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
    if "weak_stamp" in E:
        place(out, to_st(stamp_sfx()), E["weak_stamp"])
    if "note_stick" in E:
        place(out, to_st(click(f=2800, tau=0.005, n=0.04, body=0.25, fb=420)), E["note_stick"])
    if "friends_laugh" in E:
        place(out, to_st(bell([(1568, 1.0, 1.0), (3136, 0.5, 0.7)], 0.6, 0.18) * 0.55), E["friends_laugh"])
    if "order_stamp" in E:
        place(out, to_st(stamp_sfx()), E["order_stamp"])
    if "paper_slap" in E:
        place(out, to_st(stamp_sfx() * 0.85), E["paper_slap"])

    for sid in ("S12", "S13", "S15"):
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
