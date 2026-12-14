"""slinky-spring, first half: S1-S9."""
from __future__ import annotations

from dataclasses import replace

from toon.core import WIDTH, Camera
from toon.stage import CameraRig, blur_whip
from toon.stage.camera import clamp_camera
from toon.films.pet_rock import cast as C
from toon.films.pet_rock import gary as G
from toon.films.pet_rock import props as P
from toon.films.pet_rock import sets_a as SA
from toon.films.pet_rock import sets_b as SB
from toon.films.slinky_spring import gfx as GX
from toon.films.slinky_spring.common import EV, R, ShotDef, fps

FPS = float(fps)

LP = SA.ANCHORS["desk"]["lamp_pool"]
DX, DY, DZ = LP["x"], LP["y"], LP["z"] - 4.0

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


def store_clamp(cam):
    return SB.clamp("store", cam, 8.0)


# S1: Year card 1945 over store counter
S1 = R["S1"]
cam1 = _aim_cam("S1", SX, SY - 40.0, SZ, 1.5, 1.85, set_fn=SB)


def scene_s1(i, cam):
    t = i / FPS
    pl = SB.store(t, cam)
    pl += GX.slinky_coil(0, SX, SY, SZ, scale=0.85, t=1.0)
    pl += P.year_card("1945", WIDTH / 2, 340.0, t=max(0.0, (i - EV["card_snap"]) / FPS))
    return pl, SB.STAGE_BG["store"]


# S2: Slinky + $1 / 90 MIN badge
S2 = R["S2"]
cam2 = _aim_cam("S2", SX, SY - 40.0, SZ, 1.85, 2.25, set_fn=SB)


def scene_s2(i, cam):
    t = i / FPS
    pl = SB.store(t, cam)
    pl += GX.slinky_coil(1, SX, SY - 10.0, SZ, scale=0.95, t=1.0)
    pl += GX.badge("400 SOLD", "90 MINUTES • $1 EACH", SX, SY + 120.0, SZ - 6.0, scale=0.82, t=(i - S2[0]) / FPS)
    return pl, SB.STAGE_BG["store"]


# S3: Richard (Gary) at night desk
S3 = R["S3"]
GZ3 = 40.0
GX3, GY3 = 35.0, -140.0
_eye3 = G.bust_point("eye_l", x=GX3, y=GY3, scale=0.95)[1]
rig3 = CameraRig(Camera(x=GX3 + 20.0, y=_eye3 + 60.0, zoom=1.25, focus_z=GZ3, aperture=2.0), seed=403)
rig3.push_in(S3[0], S3[1], by=1.22, y=_eye3 + 40.0)


def clamp3(cam):
    cam = SA.clamp("desk", cam, 8.0)
    x0, y0, x1, y1 = G.bust_bounds(x=GX3, y=GY3, scale=0.95)
    x, y, zm = clamp_camera(cam.x, cam.y, cam.zoom, cam.roll, (x0, y0 - 4000.0, x1, y1), GZ3, 8.0)
    return replace(cam, x=x, y=y, zoom=zm)


def scene_s3(i, cam):
    t = i / FPS
    f_blink = S3[0] + 10
    expr = "blink" if f_blink <= i < f_blink + 2 else "tired"
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += G.bust(expr, x=GX3, y=GY3, z=GZ3, scale=0.95, t=t)
    return pl, SA.STAGE_BG["desk"]


# S4: Coil knocks off shelf
S4 = R["S4"]
cam4 = _aim_cam("S4", DX, DY - 20.0, DZ, 2.3, 2.8)


def scene_s4(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    rot = 18.0 if i >= EV["spring_drop"] else 0.0
    pl += GX.slinky_coil(0, DX, DY - 30.0, DZ, scale=0.65, rot=rot, t=1.0)
    return pl, SA.STAGE_BG["desk"]


# S5: Steps down, down, down
S5 = R["S5"]
cam5 = _aim_cam("S5", DX, DY - 20.0, DZ, 2.8, 2.2)


def scene_s5(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    phase = 1 if (i - S5[0]) % 16 < 8 else 2
    pl += GX.slinky_coil(phase, DX, DY - 20.0, DZ, scale=0.72, t=1.0)
    return pl, SA.STAGE_BG["desk"]


# S6: Slinky + $1.00 price sign (dead-still punch)
S6 = R["S6"]
_x6, _y6 = SA.aim(DX, DY - 20.0, DZ, 2.5)
cam6 = Camera(x=_x6, y=_y6, zoom=2.5, focus_z=DZ, aperture=2.2)


def scene_s6(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.slinky_coil(0, DX - 55.0, DY - 20.0, DZ, scale=0.58, t=1.0)
    pl += P.price_sign("$1.00", DX + 75.0, DY - 70.0, DZ - 4.0, scale=0.45, t=t, sway=1.5)
    return pl, SA.STAGE_BG["desk"]


# S7: Department store shelves + sceptical buyer
S7 = R["S7"]
rig7 = CameraRig(Camera(x=BX, y=BY + 40.0, zoom=1.15, focus_z=BZ, aperture=1.2), seed=407)
rig7.push_in(S7[0], S7[1], by=1.18, y=BY + 20.0)


def scene_s7(i, cam):
    t = i / FPS
    pl = SB.store(t, cam)
    pl += C.buyer("sceptical", x=BX, y=BY, z=BZ, scale=1.0, t=t)
    return pl, SB.STAGE_BG["store"]


# S8: Static coil on counter (dead-still)
S8 = R["S8"]
_x8, _y8 = SB.aim(SX, SY - 20.0, SZ, 2.1)
cam8 = Camera(x=_x8, y=_y8, zoom=2.1, focus_z=SZ, aperture=2.2)


def scene_s8(i, cam):
    t = i / FPS
    pl = SB.store(t, cam)
    pl += GX.slinky_coil(0, SX, SY, SZ, scale=0.85, t=1.0)
    return pl, SB.STAGE_BG["store"]


# S9: Ramp in aisle
S9 = R["S9"]
cam9 = _aim_cam("S9", SX, SY - 20.0, SZ, 1.7, 2.1, set_fn=SB)


def scene_s9(i, cam):
    t = i / FPS
    pl = SB.store(t, cam)
    pl += GX.ramp(SX, SY + 15.0, SZ, scale=0.95)
    pl += GX.slinky_coil(0, SX - 110.0, SY - 55.0, SZ - 4.0, scale=0.55, t=(i - S9[0]) / FPS)
    return pl, SB.STAGE_BG["store"]


SHOTS: list[ShotDef] = [
    ShotDef("S1", scene_s1, cam1, clamp=store_clamp, name="S1 1945 store"),
    ShotDef("S2", scene_s2, cam2, clamp=store_clamp, name="S2 400 in 90 min"),
    ShotDef("S3", scene_s3, rig3, enter=blur_whip("left", 5), clamp=clamp3, name="S3 Richard at desk"),
    ShotDef("S4", scene_s4, cam4, clamp=desk_clamp, name="S4 spring tips"),
    ShotDef("S5", scene_s5, cam5, clamp=desk_clamp, name="S5 steps down"),
    ShotDef("S6", scene_s6, lambda i: cam6, clamp=desk_clamp, name="S6 $1.00 sign"),
    ShotDef("S7", scene_s7, rig7, enter=blur_whip("right", 5), clamp=store_clamp, name="S7 store buyer"),
    ShotDef("S8", scene_s8, lambda i: cam8, clamp=store_clamp, name="S8 static coil"),
    ShotDef("S9", scene_s9, cam9, clamp=store_clamp, name="S9 ramp set up"),
]


def prewarm():
    for p in (0, 1, 2):
        GX.slinky_coil_sprite(p)
    GX.ramp_sprite()
