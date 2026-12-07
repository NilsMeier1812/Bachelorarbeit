#!/usr/bin/env python3
"""Titelbild (16,88 x 9 cm, 300 dpi) aus MuJoCo-Rendering des G1 und optional einem Foto des echten G1.

Ohne Foto:  python3 scripts/titelbild.py                 -> Bilder/titelbild.png (nur Simulation)
Mit Foto:   python3 scripts/titelbild.py --foto foto.jpg  -> links echtes Foto, rechts Simulation, weiche Ueberblendung
            [--foto-x 0.5] horizontale Bildmitte des Roboters im Foto (0..1), [--foto-zoom 1.0]
Braucht: pip install mujoco pillow numpy, libosmesa6; G1-Repo als Nachbarordner ../G1.
"""
import argparse, os, sys
os.environ.setdefault("MUJOCO_GL", "osmesa"); os.environ.setdefault("PYOPENGL_PLATFORM", "osmesa")
import numpy as np
from PIL import Image, ImageOps

W, H = 1994, 1063          # 16,88 x 9 cm bei 300 dpi
SS = 2                     # Supersampling
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G1 = os.path.join(os.path.dirname(REPO), "G1", "unitree_mujoco", "unitree_robots", "g1")
# Winkpose: rechter Arm wie beispiele/arm_winken/winken.py (WINK_A), Rest locker
POSE = {"left_shoulder_pitch_joint": 0.25, "left_shoulder_roll_joint": 0.2, "left_elbow_joint": 0.9,
        "right_shoulder_pitch_joint": -1.2, "right_shoulder_roll_joint": -0.3, "right_elbow_joint": 0.9,
        "left_hip_pitch_joint": -0.1, "right_hip_pitch_joint": -0.1, "left_knee_joint": 0.3,
        "right_knee_joint": 0.3, "left_ankle_pitch_joint": -0.2, "right_ankle_pitch_joint": -0.2}


def render(lookat):
    import mujoco
    w, h = W * SS, H * SS
    xml = open(os.path.join(G1, "scene_29dof.xml")).read()
    xml = xml.replace('<global azimuth', f'<global offwidth="{w}" offheight="{h}" azimuth')
    xml = xml.replace('<visual>', '<visual><quality shadowsize="8192" offsamples="8"/>')
    tmp = os.path.join(G1, "_titelbild_tmp.xml"); open(tmp, "w").write(xml)
    try:
        m = mujoco.MjModel.from_xml_path(tmp)
    finally:
        os.remove(tmp)
    d = mujoco.MjData(m); d.qpos[2] = 0.793
    for k, v in POSE.items():
        d.qpos[m.joint(k).qposadr[0]] = v
    mujoco.mj_forward(m, d)
    r = mujoco.Renderer(m, h, w)
    cam = mujoco.MjvCamera(); cam.lookat[:] = lookat
    cam.distance, cam.azimuth, cam.elevation = 2.3, -160, -4
    r.update_scene(d, cam)
    img = Image.fromarray(r.render()).resize((W, H), Image.LANCZOS)
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--foto"); ap.add_argument("--foto-x", type=float, default=0.5)
    ap.add_argument("--foto-zoom", type=float, default=1.0)
    ap.add_argument("--platzhalter", action="store_true", help="Vorschau mit grauem Feld statt Foto")
    ap.add_argument("--out", default=os.path.join(REPO, "Bilder", "titelbild.png"))
    a = ap.parse_args()
    if not (a.foto or a.platzhalter):
        out = render([0, 0, 0.66])
    else:
        sim = render([0.33, -0.6, 0.66])            # Roboter im rechten Drittel
        if a.foto:
            f = ImageOps.exif_transpose(Image.open(a.foto)).convert("RGB")
            s = max(W / f.width, H / f.height) * a.foto_zoom
            f = f.resize((round(f.width * s), round(f.height * s)), Image.LANCZOS)
            # Roboter im Foto auf 27 % der Coverbreite legen
            x0 = int(min(max(a.foto_x * f.width - 0.27 * W, 0), f.width - W))
            y0 = (f.height - H) // 2
            foto = f.crop((x0, y0, x0 + W, y0 + H))
        else:
            from PIL import ImageDraw
            foto = Image.new("RGB", (W, H), (205, 205, 205))
            ImageDraw.Draw(foto).text((0.27 * W, H / 2), "Foto echter G1", fill=(90, 90, 90), anchor="mm",
                                       font_size=70)
        x = np.linspace(0, 1, W)
        alpha = np.clip((x - 0.42) / 0.16, 0, 1)    # Ueberblendung 42-58 % der Breite
        alpha = alpha * alpha * (3 - 2 * alpha)
        mask = Image.fromarray((np.tile(alpha, (H, 1)) * 255).astype(np.uint8))
        out = Image.composite(sim, foto, mask)
    out.save(a.out, dpi=(300, 300))
    print("geschrieben:", a.out, out.size)
    os._exit(0)


if __name__ == "__main__":
    main()
