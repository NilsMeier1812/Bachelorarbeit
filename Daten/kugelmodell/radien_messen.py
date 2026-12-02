# Misst die größten Kugelradien je Kettenglied des Kugelmodells (arm_geometry.py) für Inspire- und Haken-Hand.
# Code-Prüfung Kap. 7 am 02.12.2026 gegen G1 BA-Stable c50a8bf (Pfad PKG anpassen). Braucht pinocchio (pip install pin).
import sys, types, os
import numpy as np
PKG = "/home/user/g1-ba/g1pilot"
m = types.ModuleType("ament_index_python"); pk = types.ModuleType("ament_index_python.packages")
pk.get_package_share_directory = lambda n: PKG
m.packages = pk; sys.modules["ament_index_python"] = m; sys.modules["ament_index_python.packages"] = pk
sys.path.insert(0, PKG)
from g1pilot.utils.ik_solver import G1IKSolver
from g1pilot.manipulation.arm_geometry import ArmGeometry
for name, u in [("inspire", "g1_29dof_inspire_ftp.urdf"), ("haken", "g1_29dof_hand_haken.urdf")]:
    ik = G1IKSolver(urdf_path=os.path.join(PKG, "description_files/urdf", u),
                    mesh_dir=os.path.dirname(PKG), debug=False)
    g = ArmGeometry(ik.model, ik.collision_model)
    for side in ("left", "right"):
        sp = g.spheres[side]
        print(name, side, "n spheres", len(sp["r"]))
        for kind, idx in (("env", sp["env_idx"]), ("self", sp["self_idx"])):
            for k in range(7):
                sel = idx[sp["link"][idx] == k]
                if len(sel):
                    print(f"  {kind} link{k}: n={len(sel)} rmax={sp['r'][sel].max()*100:.2f} cm")
    print("body spheres rmax cm:", [round(float(r.max())*100, 2) for _, c, r in g._body])
