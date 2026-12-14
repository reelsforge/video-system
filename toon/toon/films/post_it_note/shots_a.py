"""post-it-note, first half: S1-S9."""
from __future__ import annotations

from dataclasses import replace

from toon.core import WIDTH, Camera
from toon.stage import CameraRig
from toon.stage.camera import clamp_camera
from toon.films.pet_rock import gary as G
from toon.films.pet_rock import props as P
from toon.films.pet_rock import sets_a as SA
from toon.films.post_it_note import gfx as GX
from toon.films.post_it_note.common import EV, R, ShotDef, fps

FPS = float(fps)

LP = SA.ANCHORS["desk"]["lamp_pool"]
DX, DY, DZ = LP["x"], LP["y"], LP["z"] - 4.0


def _aim_cam(sid: str, cx: float, cy: float, z: float, z0: float, z1: float, ap: float = 2.0):
    a, b = R[sid]
    def f(i):
        u = min(1.0, max(0.0, (i - a) / max(1, b - 1 - a)))
        zm = z0 * (z1 / z0) ** u
        x, y = SA.aim(cx, cy, z, zm)
        return Camera(x=x, y=y, zoom=zm, focus_z=z, aperture=ap)
    return f


def desk_clamp(cam):
    return SA.clamp("desk", cam, 8.0)


# S1: Year card 1980 over yellow sticky note
S1 = R["S1"]
cam1 = _aim_cam("S1", DX, DY - 30.0, DZ, 2.2, 2.7)


def scene_s1(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.sticky_note("POST-IT", DX, DY - 20.0, DZ, scale=0.85, rot=-2.0, peeled=True, t=1.0)
    pl += P.year_card("1980", WIDTH / 2, 340.0, t=max(0.0, (i - EV["card_snap"]) / FPS))
    return pl, SA.STAGE_BG["desk"]


# S2: Canary yellow note peeling cleanly
S2 = R["S2"]
cam2 = _aim_cam("S2", DX, DY - 20.0, DZ, 2.5, 3.1, ap=2.2)


def scene_s2(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.sticky_note("PEEL ME", DX, DY - 20.0, DZ, scale=0.92, rot=2.0, peeled=True, t=1.0)
    return pl, SA.STAGE_BG["desk"]


# S3: Engineer (Gary) tired at night desk
S3 = R["S3"]
GZ3 = 40.0
GX3, GY3 = 35.0, -140.0
_eye3 = G.bust_point("eye_l", x=GX3, y=GY3, scale=0.95)[1]
rig3 = CameraRig(Camera(x=GX3 + 20.0, y=_eye3 + 60.0, zoom=1.25, focus_z=GZ3, aperture=2.0), seed=603)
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


# S4: Glue bottle + SUPER GLUE badge
S4 = R["S4"]
cam4 = _aim_cam("S4", DX, DY - 20.0, DZ, 2.3, 2.8)


def scene_s4(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.glue_bottle(DX - 65.0, DY - 20.0, DZ, scale=0.75, t=1.0)
    pl += GX.badge("SUPER GLUE", "AEROSPACE", DX + 55.0, DY - 10.0, DZ - 6.0, scale=0.58, t=(i - S4[0]) / FPS)
    return pl, SA.STAGE_BG["desk"]


# S5: Weak glue stamp (dead-still punch)
S5 = R["S5"]
_x5, _y5 = SA.aim(DX, DY - 20.0, DZ, 2.5)
cam5 = Camera(x=_x5, y=_y5, zoom=2.5, focus_z=DZ, aperture=2.2)


def scene_s5(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.sticky_note("OOPS", DX, DY - 30.0, DZ, scale=0.82, rot=6.0, peeled=True, t=1.0)
    if i >= EV["weak_stamp"]:
        pl += GX.badge("WEAK GLUE", "PEELS RIGHT OFF", DX, DY + 95.0, DZ - 6.0,
                       scale=0.64, rot=-2.0, t=(i - EV["weak_stamp"]) / FPS, bg="#f9be54")
    return pl, SA.STAGE_BG["desk"]


# S6: Six years pass
S6 = R["S6"]
cam6 = _aim_cam("S6", DX, DY - 20.0, DZ, 2.7, 2.15)


def scene_s6(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.glue_bottle(DX, DY - 10.0, DZ, scale=0.72, rot=12.0, t=1.0)
    pl += P.year_card("6 YEARS", WIDTH / 2, 340.0, t=(i - S6[0]) / FPS)
    return pl, SA.STAGE_BG["desk"]


# S7: Art Fry with idea
S7 = R["S7"]
rig7 = CameraRig(Camera(x=GX3 + 20.0, y=_eye3 + 60.0, zoom=1.22, focus_z=GZ3, aperture=2.0), seed=607)
rig7.push_in(S7[0], S7[1], by=1.22, y=_eye3 + 40.0)


def scene_s7(i, cam):
    t = i / FPS
    f_blink = S7[0] + 6
    expr = "tired" if i < f_blink else ("blink" if i < f_blink + 2 else "idea")
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += G.bust(expr, x=GX3, y=GY3, z=GZ3, scale=0.95, t=t)
    return pl, SA.STAGE_BG["desk"]


# S8: Open booklet (hymnal)
S8 = R["S8"]
cam8 = _aim_cam("S8", DX, DY - 20.0, DZ, 2.2, 2.7)


def scene_s8(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += P.booklet(DX, DY + 40.0, DZ, scale=0.72, open=1.0, title=False)
    return pl, SA.STAGE_BG["desk"]


# S9: Remembers weak glue -> AHA!
S9 = R["S9"]
cam9 = _aim_cam("S9", DX, DY - 20.0, DZ, 2.3, 2.85)


def scene_s9(i, cam):
    t = i / FPS
    pl = SA.desk(t, cam, typing=0.0, chair=False)
    pl += GX.sticky_note("AHA!", DX, DY - 20.0, DZ, scale=0.88, rot=-3.0, peeled=True, t=(i - S9[0]) / FPS)
    return pl, SA.STAGE_BG["desk"]


SHOTS: list[ShotDef] = [
    ShotDef("S1", scene_s1, cam1, clamp=desk_clamp, name="S1 1980 note"),
    ShotDef("S2", scene_s2, cam2, clamp=desk_clamp, name="S2 peel note"),
    ShotDef("S3", scene_s3, rig3, clamp=clamp3, name="S3 Spencer tired"),
    ShotDef("S4", scene_s4, cam4, clamp=desk_clamp, name="S4 super glue"),
    ShotDef("S5", scene_s5, lambda i: cam5, clamp=desk_clamp, name="S5 weak glue"),
    ShotDef("S6", scene_s6, cam6, clamp=desk_clamp, name="S6 6 years"),
    ShotDef("S7", scene_s7, rig7, clamp=clamp3, name="S7 Art Fry idea"),
    ShotDef("S8", scene_s8, cam8, clamp=desk_clamp, name="S8 hymnal"),
    ShotDef("S9", scene_s9, cam9, clamp=desk_clamp, name="S9 AHA note"),
]


def prewarm():
    for txt, p in (("POST-IT", True), ("PEEL ME", True), ("OOPS", True), ("AHA!", True), ("BOOKMARK", False)):
        GX.sticky_note_sprite(txt, p)
    GX.glue_bottle_sprite()
