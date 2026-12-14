"""post-it-note, second half: S10-S18."""
from __future__ import annotations

from dataclasses import replace

from toon.core import Camera
from toon.stage import CameraRig, blur_whip
from toon.stage.camera import clamp_camera
from toon.films.pet_rock import cast as C
from toon.films.pet_rock import gary as G
from toon.films.pet_rock import props as P
from toon.films.pet_rock import sets_a as SA
from toon.films.pet_rock import sets_b as SB
from toon.films.post_it_note import gfx as GX
from toon.films.post_it_note.common import EV, R, ShotDef, fps

FPS = float(fps)

LP = SA.ANCHORS["desk"]["lamp_pool"]
DX, DY, DZ = LP["x"], LP["y"], LP["z"] - 4.0
BA = SA.ANCHORS["bar"]
FR = BA["friends"]
SC = SB.ANCHORS["store"]["counter_top_left"]
SX, SY, SZ = -150.0, SC["y"] - 40.0, SC["z"] - 4.0
BX, BY, BZ = SB.ANCHORS["store"]["buyer_bust"]["x"], SB.ANCHORS["store"]["buyer_bust"]["y"] - 220.0, SB.ANCHORS["store"]["buyer_bust"]["z"]


def _aim_cam(sid: str, cx: float, cy: float, z: float, z0: float, z1: float, set_fn=SA, ap: float = 2.0):
    a, b = R[sid]
    def f(i):
        u = min(1.0, max(0.0, (i - a) / max(1, b - 1 - a)))
        zm = z0 * (z1 / z0) ** u
        x, y = set_fn.aim(cx, cy, z, zm)
        return Camera(x=x, y=y, zoom=zm, focus_z=z, aperture=ap)
    return f


def desk_clamp(cam):
    return SA.clamp("desk", cam, 8.0)


def bar_clamp(cam):
    return SA.clamp("bar", cam, 8.0)


def store_clamp(cam):
    return SB.clamp("store", cam, 8.0)


# S10: Canary yellow note + tick
S10 = R["S10"]
cam10 = _aim_cam("S10", DX, DY - 20.0, DZ, 2.4, 3.0)


def scene_s10(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.sticky_note("BOOKMARK", DX, DY - 20.0, DZ, scale=0.88, peeled=False, t=1.0)
    if i >= EV["note_stick"]:
        pl += P.tick(DX + 70.0, DY + 50.0, DZ - 6.0, scale=0.9, k=min(1.0, (i - EV["note_stick"]) / 4.0))
    return pl, SA.STAGE_BG["desk"]


# S11: Peels off, no tear
S11 = R["S11"]
cam11 = _aim_cam("S11", DX, DY - 20.0, DZ, 2.8, 2.3)


def scene_s11(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.sticky_note("NO TEAR", DX, DY - 20.0, DZ, scale=0.88, rot=-3.0, peeled=True, t=(i - S11[0]) / FPS)
    return pl, SA.STAGE_BG["desk"]


# S12: Coworkers cheering with yellow notes
S12 = R["S12"]
FR_S = 0.44
_tbl = C.friends_point("table", scale=FR_S)
FR_X = FR["x"] - _tbl[0]
FR_Y = FR["table_top_y"] + 70.0 * FR_S - _tbl[1] + 55.0
rig12 = CameraRig(Camera(x=FR["x"] - 40.0, y=FR["y"] - 140.0, zoom=1.18, focus_z=FR["z"], aperture=1.0), seed=612)
rig12.push_in(S12[0], S12[1], by=1.18, x=FR["x"], y=FR["y"] - 120.0)


def scene_s12(i, cam):
    t = i / FPS
    pl = SA.bar(t, cam, table=False)
    pl += C.friends("laugh", x=FR_X, y=FR_Y, z=FR["z"], scale=FR_S, t=t)
    pl += GX.sticky_note("CALL!", FR["x"] - 110.0, FR["y"] - 140.0, FR["z"] - 40.0, scale=0.35, rot=-6.0, t=(i - S12[0]) / FPS)
    pl += GX.sticky_note("SIGN!", FR["x"] + 90.0, FR["y"] - 160.0, FR["z"] - 40.0, scale=0.35, rot=5.0, t=(i - S12[0] - 6) / FPS)
    return pl, SA.STAGE_BG["bar"]


# S13: Free samples to Boise
S13 = R["S13"]
cam13 = _aim_cam("S13", SX, SY - 20.0, SZ, 1.6, 2.0, set_fn=SB)


def scene_s13(i, cam):
    t = i / FPS
    pl = SB.store(t, cam)
    pl += P.box_closed(SX, SY + 40.0, SZ, scale=0.32)
    pl += GX.badge("BOISE BLITZ", "FREE SAMPLES", SX, SY + 110.0, SZ - 6.0, scale=0.78, t=(i - S13[0]) / FPS)
    return pl, SB.STAGE_BG["store"]


# S14: 90% reorder (buyer impressed)
S14 = R["S14"]
rig14 = CameraRig(Camera(x=BX, y=BY + 20.0, zoom=1.22, focus_z=BZ, aperture=1.2), seed=614)
rig14.push_in(S14[0], S14[1], by=1.22, y=BY + 10.0)


def scene_s14(i, cam):
    t = i / FPS
    k = min(1.0, max(0.0, (i - S14[0]) / 10.0))
    pl = SB.store(t, cam)
    pl += C.buyer("impressed", x=BX, y=BY, z=BZ, scale=1.0, t=t, k=k)
    pl += GX.badge("90%", "REORDER RATE", BX + 120.0, BY - 120.0, BZ - 10.0, scale=0.72, t=(i - S14[0]) / FPS)
    return pl, SB.STAGE_BG["store"]


# S15: 1980 nationwide launch (order form + ORDERED stamp)
S15 = R["S15"]
cam15 = _aim_cam("S15", DX, DY - 20.0, DZ, 2.3, 2.85)


def scene_s15(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += P.order_form(DX, DY - 20.0, DZ, scale=0.48, stamped=1.0 if i >= EV["order_stamp"] else 0.0, word="ORDERED")
    return pl, SA.STAGE_BG["desk"]


# S16: Newspapers write
S16 = R["S16"]
cam16 = _aim_cam("S16", DX, DY - 20.0, DZ, 2.3, 2.85)


def scene_s16(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    spin = min(1.0, max(0.0, (i - S16[0]) / 10.0))
    pl += P.newspaper("POST-IT CRAZE", DX, DY - 20.0, DZ - 4.0, scale=0.52, spin=spin)
    return pl, SA.STAGE_BG["desk"]


# S17: Art Fry grinning + banknotes
S17 = R["S17"]
GZ17 = 40.0
GX17, GY17 = 35.0, -140.0
_eye17 = G.bust_point("eye_l", x=GX17, y=GY17, scale=0.95)[1]
rig17 = CameraRig(Camera(x=GX17 + 20.0, y=_eye17 + 60.0, zoom=1.22, focus_z=GZ17, aperture=2.0), seed=617)
rig17.push_in(S17[0], S17[1], by=1.24, y=_eye17 + 40.0)


def clamp17(cam):
    cam = SA.clamp("desk", cam, 8.0)
    x0, y0, x1, y1 = G.bust_bounds(x=GX17, y=GY17, scale=0.95)
    x, y, zm = clamp_camera(cam.x, cam.y, cam.zoom, cam.roll, (x0, y0 - 4000.0, x1, y1), GZ17, 8.0)
    return replace(cam, x=x, y=y, zoom=zm)


def scene_s17(i, cam):
    t = i / FPS
    f_blink = S17[0] + 6
    expr = "idea" if i < f_blink else ("blink" if i < f_blink + 2 else "grin")
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += G.bust(expr, x=GX17, y=GY17, z=GZ17, scale=0.95, t=t)
    pl += P.banknotes(t, seed=1980, n=12, width=1080, height=1300)
    return pl, SA.STAGE_BG["desk"]


# S18: Sunset desk + end card
S18 = R["S18"]
rig18 = CameraRig(Camera(x=DX + 10.0, y=DY - 30.0, zoom=1.45, focus_z=DZ, aperture=1.4), seed=618)
rig18.pull_out(S18[0], S18[1], by=1.25, x=DX, y=DY - 40.0)


def scene_s18(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, mode="sunset", typing=0.0, lamp=0.0)
    pl += GX.sticky_note("POST-IT", DX, DY - 20.0, DZ, scale=0.72, peeled=True, t=1.0)
    tail_start = S18[1] - int(3.0 * FPS)
    if i >= tail_start:
        pl += P.end_card("A failed product is often", "just in the wrong room.", (i - tail_start) / FPS)
    return pl, SA.STAGE_BG["desk"]


SHOTS: list[ShotDef] = [
    ShotDef("S10", scene_s10, cam10, clamp=desk_clamp, name="S10 canary bookmark"),
    ShotDef("S11", scene_s11, cam11, clamp=desk_clamp, name="S11 no tear"),
    ShotDef("S12", scene_s12, rig12, enter=blur_whip("right", 5), clamp=bar_clamp, name="S12 coworkers"),
    ShotDef("S13", scene_s13, cam13, enter=blur_whip("left", 5), clamp=store_clamp, name="S13 Boise blitz"),
    ShotDef("S14", scene_s14, rig14, clamp=store_clamp, name="S14 90% reorder"),
    ShotDef("S15", scene_s15, cam15, enter=blur_whip("right", 5), clamp=desk_clamp, name="S15 1980 launch"),
    ShotDef("S16", scene_s16, cam16, clamp=desk_clamp, name="S16 newspaper"),
    ShotDef("S17", scene_s17, rig17, clamp=clamp17, name="S17 Art Fry grins"),
    ShotDef("S18", scene_s18, rig18, clamp=desk_clamp, name="S18 sunset + end card"),
]


def prewarm():
    for txt, p in (("NO TEAR", True), ("CALL!", False), ("SIGN!", False)):
        GX.sticky_note_sprite(txt, p)
