"""play-doh-putty, first half: S1-S9."""
from __future__ import annotations

from dataclasses import replace

from toon.core import WIDTH, Camera
from toon.stage import CameraRig, blur_whip
from toon.stage.camera import clamp_camera
from toon.films.pet_rock import gary as G
from toon.films.pet_rock import props as P
from toon.films.pet_rock import sets_a as SA
from toon.films.pet_rock import sets_b as SB
from toon.films.play_doh_putty import gfx as GX
from toon.films.play_doh_putty.common import EV, R, ShotDef, fps

FPS = float(fps)

LP = SA.ANCHORS["desk"]["lamp_pool"]
DX, DY, DZ = LP["x"], LP["y"], LP["z"] - 4.0
SC = SB.ANCHORS["store"]["counter_top_left"]
SX, SY, SZ = -150.0, SC["y"] - 40.0, SC["z"] - 4.0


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


# S1: Year card 1956 over yellow tub
S1 = R["S1"]
cam1 = _aim_cam("S1", SX, SY - 40.0, SZ, 1.5, 1.85, set_fn=SB)


def scene_s1(i, cam):
    t = i / FPS
    pl = SB.store(t, cam)
    pl += GX.tub(SX, SY - 10.0, SZ, scale=0.9, t=1.0)
    pl += P.year_card("1956", WIDTH / 2, 340.0, t=max(0.0, (i - EV["card_snap"]) / FPS))
    return pl, SB.STAGE_BG["store"]


# S2: Tub with WALLPAPER CLEANER badge
S2 = R["S2"]
cam2 = _aim_cam("S2", SX, SY - 40.0, SZ, 1.85, 2.25, set_fn=SB)


def scene_s2(i, cam):
    t = i / FPS
    pl = SB.store(t, cam)
    pl += GX.tub(SX, SY - 10.0, SZ, scale=0.95, t=1.0)
    pl += GX.badge("CLEANER?", "KIDS LOVE IT", SX, SY + 125.0, SZ - 6.0, scale=0.82, t=(i - S2[0]) / FPS)
    return pl, SB.STAGE_BG["store"]


# S3: Joe (Gary) tired at night desk
S3 = R["S3"]
GZ3 = 40.0
GX3, GY3 = 35.0, -140.0
_eye3 = G.bust_point("eye_l", x=GX3, y=GY3, scale=0.95)[1]
rig3 = CameraRig(Camera(x=GX3 + 20.0, y=_eye3 + 60.0, zoom=1.25, focus_z=GZ3, aperture=2.0), seed=503)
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


# S4: Grey putty lump
S4 = R["S4"]
cam4 = _aim_cam("S4", DX, DY - 20.0, DZ, 2.3, 2.8)


def scene_s4(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.putty_lump(DX, DY - 15.0, DZ, scale=0.95, color="#8d9299", t=1.0)
    return pl, SA.STAGE_BG["desk"]


# S5: ZERO ORDERS stamp (dead-still punch)
S5 = R["S5"]
_x5, _y5 = SA.aim(DX, DY - 20.0, DZ, 2.5)
cam5 = Camera(x=_x5, y=_y5, zoom=2.5, focus_z=DZ, aperture=2.2)


def scene_s5(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += P.order_form(DX, DY - 20.0, DZ, scale=0.48, stamped=1.0 if i >= EV["zero_stamp"] else 0.0, word="CANCELLED")
    return pl, SA.STAGE_BG["desk"]


# S6: Wide desk, idea
S6 = R["S6"]
rig6 = CameraRig(Camera(x=DX - 10.0, y=DY - 60.0, zoom=1.35, focus_z=DZ, aperture=1.2), seed=506)
rig6.pull_out(S6[0], S6[1], by=1.18, x=DX, y=DY - 40.0)


def scene_s6(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0)
    pl += GX.tub(DX, DY - 20.0, DZ, scale=0.68, color="#d8cbb8", label="CLEANER", lid="#555555", t=1.0)
    return pl, SA.STAGE_BG["desk"]


# S7: Three bright sculpted shapes pop in
S7 = R["S7"]
cam7 = _aim_cam("S7", DX, DY - 20.0, DZ, 2.3, 2.85)


def scene_s7(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.putty_lump(DX - 95.0, DY - 20.0, DZ, scale=0.58, color="#cd2f27", t=(i - S7[0]) / FPS)
    pl += GX.putty_lump(DX, DY - 20.0, DZ - 2.0, scale=0.62, color="#ffe21a", t=(i - S7[0] - 5) / FPS)
    pl += GX.putty_lump(DX + 95.0, DY - 20.0, DZ, scale=0.58, color="#1c7ed6", t=(i - S7[0] - 10) / FPS)
    return pl, SA.STAGE_BG["desk"]


# S8: Drops cleaning label
S8 = R["S8"]
cam8 = _aim_cam("S8", DX, DY - 20.0, DZ, 2.4, 2.95)


def scene_s8(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.tub(DX, DY - 20.0, DZ, scale=0.72, color="#d8cbb8", label="OLD", lid="#555555", t=1.0)
    pl += GX.badge("REBRAND", "NO MORE CLEANER", DX, DY + 90.0, DZ - 6.0, scale=0.62, t=(i - S8[0]) / FPS, bg="#ffffff")
    return pl, SA.STAGE_BG["desk"]


# S9: Red, yellow, blue tubs
S9 = R["S9"]
cam9 = _aim_cam("S9", DX, DY - 20.0, DZ, 2.2, 2.7)


def scene_s9(i, cam):
    t = i / FPS
    dt = max(0.0, (i - EV["color_pop"]) / FPS)
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.tub(DX - 100.0, DY - 20.0, DZ, scale=0.52, color="#cd2f27", label="RED", lid="#ffe21a", t=dt)
    pl += GX.tub(DX, DY - 20.0, DZ - 2.0, scale=0.56, color="#ffe21a", label="YELLOW", lid="#cd2f27", t=max(0.0, dt - 0.15))
    pl += GX.tub(DX + 100.0, DY - 20.0, DZ, scale=0.52, color="#1c7ed6", label="BLUE", lid="#ffe21a", t=max(0.0, dt - 0.30))
    return pl, SA.STAGE_BG["desk"]


SHOTS: list[ShotDef] = [
    ShotDef("S1", scene_s1, cam1, clamp=store_clamp, name="S1 1956 store"),
    ShotDef("S2", scene_s2, cam2, clamp=store_clamp, name="S2 cleaner tub"),
    ShotDef("S3", scene_s3, rig3, enter=blur_whip("left", 5), clamp=clamp3, name="S3 Joe at desk"),
    ShotDef("S4", scene_s4, cam4, clamp=desk_clamp, name="S4 grey putty"),
    ShotDef("S5", scene_s5, lambda i: cam5, clamp=desk_clamp, name="S5 zero orders"),
    ShotDef("S6", scene_s6, rig6, clamp=desk_clamp, name="S6 wide desk"),
    ShotDef("S7", scene_s7, cam7, clamp=desk_clamp, name="S7 kids sculpt"),
    ShotDef("S8", scene_s8, cam8, clamp=desk_clamp, name="S8 drop label"),
    ShotDef("S9", scene_s9, cam9, clamp=desk_clamp, name="S9 three colors"),
]


def prewarm():
    GX.tub_sprite()
    GX.tub_sprite("#d8cbb8", "CLEANER", "#555555")
    GX.tub_sprite("#d8cbb8", "OLD", "#555555")
    GX.tub_sprite("#cd2f27", "RED", "#ffe21a")
    GX.tub_sprite("#ffe21a", "YELLOW", "#cd2f27")
    GX.tub_sprite("#1c7ed6", "BLUE", "#ffe21a")
    for c in ("#8d9299", "#cd2f27", "#ffe21a", "#1c7ed6"):
        GX.putty_lump_sprite(c)
