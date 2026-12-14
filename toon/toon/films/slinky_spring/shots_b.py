"""slinky-spring, second half: S10-S18."""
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
from toon.films.slinky_spring import gfx as GX
from toon.films.slinky_spring.common import EV, R, ShotDef, fps

FPS = float(fps)

LP = SA.ANCHORS["desk"]["lamp_pool"]
DX, DY, DZ = LP["x"], LP["y"], LP["z"] - 4.0
SC = SB.ANCHORS["store"]["counter_top_left"]
SX, SY, SZ = -150.0, SC["y"] - 40.0, SC["z"] - 4.0
BX, BY, BZ = SB.ANCHORS["store"]["buyer_bust"]["x"], SB.ANCHORS["store"]["buyer_bust"]["y"] - 220.0, SB.ANCHORS["store"]["buyer_bust"]["z"]
REG = SB.ANCHORS["store"]["register"]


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


def tv_clamp(cam):
    return SB.clamp("tv", cam, 8.0)


# S10: Step. Flip. Step. Flip.
S10 = R["S10"]
cam10 = _aim_cam("S10", SX, SY - 20.0, SZ, 1.8, 2.25, set_fn=SB)


def scene_s10(i, cam):
    t = i / FPS
    pl = SB.store(t, cam)
    pl += GX.ramp(SX, SY + 15.0, SZ, scale=0.95)
    u = ((i - S10[0]) % 16) / 16.0
    phase = 1 if u < 0.5 else 2
    pl += GX.slinky_coil(phase, SX - 50.0 + u * 130.0, SY - 35.0 + u * 50.0, SZ - 4.0, scale=0.60, t=1.0)
    return pl, SB.STAGE_BG["store"]


# S11: Buyer impressed
S11 = R["S11"]
rig11 = CameraRig(Camera(x=BX, y=BY + 20.0, zoom=1.22, focus_z=BZ, aperture=1.2), seed=411)
rig11.push_in(S11[0], S11[1], by=1.22, y=BY + 10.0)


def scene_s11(i, cam):
    t = i / FPS
    k = min(1.0, max(0.0, (i - S11[0]) / 10.0))
    pl = SB.store(t, cam)
    pl += C.buyer("impressed", x=BX, y=BY, z=BZ, scale=1.0, t=t, k=k)
    return pl, SB.STAGE_BG["store"]


# S12: Register + SOLD OUT 400
S12 = R["S12"]
cam12 = _aim_cam("S12", REG["x"] - 60.0, REG["y"] - 40.0, REG["z"], 1.7, 2.1, set_fn=SB)


def scene_s12(i, cam):
    t = i / FPS
    dr = 1.0 if i >= EV["register_1"] else 0.0
    pl = SB.store(t, cam, drawer=dr, keys=dr)
    if i >= EV["register_1"]:
        pl += GX.badge("SOLD OUT", "400 IN 90 MIN", REG["x"] - 80.0, REG["y"] - 140.0, REG["z"] - 8.0,
                       scale=0.85, t=(i - EV["register_1"]) / FPS)
    return pl, SB.STAGE_BG["store"]


# S13: One dollar a coil + banknotes
S13 = R["S13"]
cam13 = _aim_cam("S13", SX, SY - 20.0, SZ, 2.1, 1.65, set_fn=SB)


def scene_s13(i, cam):
    t = i / FPS
    pl = SB.store(t, cam)
    pl += GX.slinky_coil(0, SX, SY, SZ, scale=0.8, t=1.0)
    pl += P.banknotes(t, seed=1945, n=14, width=1080, height=1300)
    return pl, SB.STAGE_BG["store"]


# S14: Newspapers print the story
S14 = R["S14"]
cam14 = _aim_cam("S14", DX, DY - 20.0, DZ, 2.3, 2.85)


def scene_s14(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    spin = min(1.0, max(0.0, (i - S14[0]) / 10.0))
    pl += P.newspaper("SLINKY SELLOUT", DX, DY - 20.0, DZ - 4.0, scale=0.52, spin=spin)
    return pl, SA.STAGE_BG["desk"]


# S15: Television shows spring walking
S15 = R["S15"]
rig15 = CameraRig(Camera(x=0.0, y=-80.0, zoom=1.15, focus_z=0.0, aperture=1.2), seed=415)
rig15.push_in(S15[0], S15[1], by=1.22, y=-90.0)


def scene_s15(i, cam):
    t = i / FPS
    pl = SB.tv_studio(t, cam)
    pl += P.tv_frame(0.0, -90.0, -4.0, scale=0.85, glare=1.0)
    pl += GX.slinky_coil(1, 0.0, -90.0, -2.0, scale=0.72, t=1.0)
    return pl, SB.STAGE_BG["tv"]


# S16: Richard grinning + banknotes
S16 = R["S16"]
GZ16 = 40.0
GX16, GY16 = 35.0, -140.0
_eye16 = G.bust_point("eye_l", x=GX16, y=GY16, scale=0.95)[1]
rig16 = CameraRig(Camera(x=GX16 + 20.0, y=_eye16 + 60.0, zoom=1.22, focus_z=GZ16, aperture=2.0), seed=416)
rig16.push_in(S16[0], S16[1], by=1.24, y=_eye16 + 40.0)


def clamp16(cam):
    cam = SA.clamp("desk", cam, 8.0)
    x0, y0, x1, y1 = G.bust_bounds(x=GX16, y=GY16, scale=0.95)
    x, y, zm = clamp_camera(cam.x, cam.y, cam.zoom, cam.roll, (x0, y0 - 4000.0, x1, y1), GZ16, 8.0)
    return replace(cam, x=x, y=y, zoom=zm)


def scene_s16(i, cam):
    t = i / FPS
    f_blink = S16[0] + 6
    expr = "idea" if i < f_blink else ("blink" if i < f_blink + 2 else "grin")
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += G.bust(expr, x=GX16, y=GY16, z=GZ16, scale=0.95, t=t)
    pl += P.banknotes(t, seed=400, n=12, width=1080, height=1300)
    return pl, SA.STAGE_BG["desk"]


# S17: Quiet repeat of coil
S17 = R["S17"]
cam17 = _aim_cam("S17", DX, DY - 20.0, DZ, 2.3, 2.75)


def scene_s17(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.slinky_coil(0, DX, DY - 20.0, DZ, scale=0.66, t=1.0)
    return pl, SA.STAGE_BG["desk"]


# S18: Sunset desk + end card
S18 = R["S18"]
rig18 = CameraRig(Camera(x=DX + 10.0, y=DY - 30.0, zoom=1.45, focus_z=DZ, aperture=1.4), seed=418)
rig18.pull_out(S18[0], S18[1], by=1.25, x=DX, y=DY - 40.0)


def scene_s18(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, mode="sunset", typing=0.0, lamp=0.0)
    pl += GX.slinky_coil(1, DX, DY - 20.0, DZ, scale=0.62, t=1.0)
    tail_start = S18[1] - int(3.0 * FPS)
    if i >= tail_start:
        pl += P.end_card("Nobody bought the steel.", "They bought the walk.", (i - tail_start) / FPS)
    return pl, SA.STAGE_BG["desk"]


SHOTS: list[ShotDef] = [
    ShotDef("S10", scene_s10, cam10, clamp=store_clamp, name="S10 step flip"),
    ShotDef("S11", scene_s11, rig11, clamp=store_clamp, name="S11 buyer impressed"),
    ShotDef("S12", scene_s12, cam12, clamp=store_clamp, name="S12 register sold out"),
    ShotDef("S13", scene_s13, cam13, clamp=store_clamp, name="S13 $1 banknotes"),
    ShotDef("S14", scene_s14, cam14, enter=blur_whip("right", 5), clamp=desk_clamp, name="S14 newspaper"),
    ShotDef("S15", scene_s15, rig15, enter=blur_whip("left", 5), clamp=tv_clamp, name="S15 television"),
    ShotDef("S16", scene_s16, rig16, enter=blur_whip("right", 5), clamp=clamp16, name="S16 Richard grins"),
    ShotDef("S17", scene_s17, cam17, clamp=desk_clamp, name="S17 quiet hold"),
    ShotDef("S18", scene_s18, rig18, clamp=desk_clamp, name="S18 sunset + end card"),
]


def prewarm():
    pass
