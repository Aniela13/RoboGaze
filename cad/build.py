#!/usr/bin/env python3
"""
RoboGaze parametric CAD builder (CadQuery) — v4.

Features:
  - Integrates the reinforced rear latch (from zed-mini/cover.stl) onto the
    OV9732 helmet with a solid mid-wall seam filler and curved lead-in ramp.
  - Splits the helmet at X=17.0 mm into `helmet-front` + `helmet-rear`.
  - REVERSED M2 split-joint fasteners: M2x12 DIN 912 heads sit recessed in the
    REAR bosses (more room, stronger print); M2 brass heat-set inserts sit in
    blind pockets inside `helmet-front` (zero weakening front holes!).
  - Hidden self-aligning crown lip across the top split seam.
  - NEW press-fit + bolted `camera-cover` with top pry notch, lens aperture,
    chamfered concentric PCB standoffs, and recessed M2 counterbores.
  - Updated `camera-case` with rear M2 brass insert bosses + M2 hinge bushings.
  - Models ALL 9 M2 socket head bolts and 9 brass heat-set inserts directly in
    the 3D assembled and exploded GLB/STEP exports.

Usage:
    python cad/build.py --robot unitree_g1 --servo sts3215
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import time
from pathlib import Path

import cadquery as cq
import numpy as np
import trimesh
import yaml
from scipy.spatial import cKDTree

REPO_ROOT = Path(__file__).resolve().parent.parent


def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def make_m2_bolt(length_mm: float, fast: dict) -> cq.Workplane:
    """Create a realistic DIN 912 M2 socket head cap screw along +X (head at X<0, seat at X=0)."""
    hd = float(fast["head_dia_mm"])
    hh = float(fast["head_height_mm"])
    sd = float(fast["shaft_dia_mm"])
    head = cq.Workplane("YZ").workplane(offset=-hh).circle(hd * 0.5).extrude(hh)
    shaft = cq.Workplane("YZ").workplane(offset=0.0).circle(sd * 0.5).extrude(length_mm)
    hex_cut = cq.Workplane("YZ").workplane(offset=-hh - 0.1).polygon(6, 1.73).extrude(1.1)
    tip_cham = (
        cq.Workplane("YZ")
        .workplane(offset=length_mm - 0.4)
        .circle(sd * 0.5)
        .workplane(offset=0.4)
        .circle(sd * 0.35)
        .loft()
    )
    return head.union(shaft).cut(hex_cut).union(tip_cham)


def make_m2_insert(fast: dict) -> cq.Workplane:
    """Create a brass M2 heat-set threaded insert along +X (flange face at X=0)."""
    ins = fast["insert"]
    od = float(ins["outer_dia_mm"])
    length = float(ins["length_mm"])
    id_bore = 1.7  # inner thread visual bore
    outer = cq.Workplane("YZ").workplane(offset=0.0).circle(od * 0.5).extrude(length)
    # Subtle stepped band for recognizable brass insert silhouette
    collar = cq.Workplane("YZ").workplane(offset=0.0).circle(od * 0.53).extrude(0.6)
    groove = (
        cq.Workplane("YZ")
        .workplane(offset=length * 0.42)
        .circle(od * 0.55)
        .extrude(0.55)
        .cut(cq.Workplane("YZ").workplane(offset=length * 0.42 - 0.1).circle(od * 0.46).extrude(0.75))
    )
    bore = cq.Workplane("YZ").workplane(offset=-0.1).circle(id_bore * 0.5).extrude(length + 0.2)
    return outer.union(collar).cut(groove).cut(bore)


def place_x_part(shape: cq.Workplane, origin: tuple[float, float, float], axis: str = "+x") -> cq.Workplane:
    """Orient a part built along +X to any cardinal axis and translate to origin."""
    s = shape
    if axis == "-x":
        s = s.rotate((0, 0, 0), (0, 0, 1), 180)
    elif axis == "+y":
        s = s.rotate((0, 0, 0), (0, 0, 1), 90)
    elif axis == "-y":
        s = s.rotate((0, 0, 0), (0, 0, 1), -90)
    return s.translate(origin)


def build_seam_filler(cfg: dict, y_c: float) -> cq.Workplane:
    sf = cfg["rear_latch"]["seam_filler"]
    pts = [(x, y_c + dy) for x, dy in sf["mid_points_xy"]]
    half_t = float(sf["half_thickness_mm"])
    z_min = float(sf["z_min_mm"])
    z_max = float(sf["z_max_mm"])
    poly = [(x + half_t, y) for x, y in pts] + [(x - half_t, y) for x, y in reversed(pts)]
    return (
        cq.Workplane("XY")
        .workplane(offset=z_min)
        .polyline(poly)
        .close()
        .extrude(z_max - z_min)
    )


def build_ov9732_helmet_with_latch(robot_cfg: dict) -> tuple[cq.Workplane, cq.Workplane]:
    head = robot_cfg["head"]
    latch_cfg = robot_cfg["rear_latch"]
    y_c = float(head["symmetry_y_mm"])
    y_shift = float(head["helmet_y_align_shift_mm"])

    helm = cq.importers.importStep(str(REPO_ROOT / "cad/source_step/ov9732_helmet_base.step")).translate((0, y_shift, 0))
    tapa = cq.importers.importStep(str(REPO_ROOT / latch_cfg["source_step"]))

    z_bot = float(latch_cfg["z_bottom_mm"])
    z_top = float(latch_cfg["z_join_top_mm"])
    width = float(latch_cfg["width_mm"])
    cut_cx = float(latch_cfg["cut_center_x_mm"])
    cut_r = float(latch_cfg["cut_radius_mm"])
    front_x = float(latch_cfg["front_trim_x_mm"])

    outer_box = cq.Workplane("XY").workplane(offset=z_bot).center(0.0, y_c).rect(160.0, width).extrude(z_top - z_bot)
    inner_cyl = cq.Workplane("XY").workplane(offset=z_bot - 1.0).center(cut_cx, y_c).circle(cut_r).extrude(z_top - z_bot + 2.0)
    front_box = cq.Workplane("XY").workplane(offset=z_bot - 1.0).center(front_x - 62.0, y_c).rect(124.0, width + 40.0).extrude(z_top - z_bot + 2.0)
    mask = outer_box.cut(inner_cyl).cut(front_box)

    latch = tapa.intersect(mask)
    chamfer_mm = float(latch_cfg.get("tip_chamfer_mm", 0.0))
    if chamfer_mm > 0:
        z_shelf = float(head["rear_shelf_z_mm"])
        cone = (
            cq.Workplane("XY")
            .workplane(offset=z_shelf - 2.2)
            .center(cut_cx, y_c)
            .circle(cut_r - 0.1)
            .workplane(offset=2.6)
            .circle(cut_r + chamfer_mm)
            .loft()
        )
        latch = latch.cut(cone)

    merged = helm.union(latch)
    if latch_cfg.get("seam_filler", {}).get("enabled", False):
        merged = merged.union(build_seam_filler(robot_cfg, y_c))

    if not merged.val().isValid():
        raise RuntimeError("Unified helmet B-Rep invalid!")
    return merged, latch


def make_streamlined_boss(
    x_start: float,
    x_end: float,
    y: float,
    z: float,
    radius: float,
    web_dy: float,
    web_dz: float,
    taper_front: bool,
) -> cq.Workplane:
    length = x_end - x_start
    cyl = cq.Workplane("YZ").workplane(offset=x_start).center(y, z).circle(radius).extrude(length)
    if taper_front:
        # Smooth, solid, BLIND tapered nose on the front half (zero holes facing forward!)
        cap_len = 2.6
        cap = (
            cq.Workplane("YZ")
            .workplane(offset=x_start - cap_len)
            .center(y, z)
            .circle(radius * 0.62)
            .workplane(offset=cap_len)
            .circle(radius)
            .loft()
        )
        body = cyl.union(cap)
    else:
        # Crisp chamfered rear end keeping solid wall around M2 counterbore (Ø4.3 mm vs Ø6.1 mm tip)
        cap_len = 1.0
        cap = (
            cq.Workplane("YZ")
            .workplane(offset=x_end)
            .center(y, z)
            .circle(radius)
            .workplane(offset=cap_len)
            .circle(radius * 0.90)
            .loft()
        )
        body = cyl.union(cap)

    if web_dy != 0.0 or web_dz != 0.0:
        wy = y + web_dy * 0.5
        wz = z + web_dz * 0.5
        ww = abs(web_dy) + radius * 0.85 if web_dy != 0.0 else radius * 1.15
        wh = abs(web_dz) + radius * 0.85 if web_dz != 0.0 else radius * 1.15
        web = cq.Workplane("YZ").workplane(offset=x_start).center(wy, wz).rect(ww, wh).extrude(length)
        body = body.union(web)

    return body


def build_alignment_lip(lip_cfg: dict, x_split: float, y_c: float, is_groove: bool = False) -> cq.Workplane:
    length = float(lip_cfg["length_mm"]) + (0.4 if is_groove else 0.0)
    clr = float(lip_cfg["clearance_mm"]) if is_groove else 0.0
    thick = float(lip_cfg["thickness_mm"]) + 2.0 * clr
    y_half = float(lip_cfg["y_half_span_mm"]) + clr
    r_mid = float(lip_cfg["arc_radius_mm"])
    z_ctr = float(lip_cfg["arc_center_z_mm"])
    r_out = r_mid + thick * 0.5
    r_in = r_mid - thick * 0.5
    ang_max = math.asin(min(0.95, y_half / r_mid))
    outer_pts = [(y_c + r_out * math.sin(a), z_ctr + r_out * math.cos(a)) for a in np.linspace(-ang_max, ang_max, 24)]
    inner_pts = [(y_c + r_in * math.sin(a), z_ctr + r_in * math.cos(a)) for a in np.linspace(ang_max, -ang_max, 24)]
    x_start = x_split - (0.3 if not is_groove else 0.0)
    return (
        cq.Workplane("YZ")
        .workplane(offset=x_start)
        .polyline(outer_pts + inner_pts)
        .close()
        .extrude(length + (0.3 if not is_groove else 0.0))
    )


def split_helmet_and_add_hinge_bushing(
    merged: cq.Workplane,
    robot_cfg: dict,
) -> tuple[cq.Workplane, cq.Workplane, list[cq.Workplane], list[cq.Workplane], dict]:
    """
    Split helmet at X=17.0 with REVERSED M2 bolts (rear head -> front brass insert)
    and sleeve-bush the front hinge ear cleanly down to Ø2.3 mm for M2 axle bolt!
    """
    head = robot_cfg["head"]
    fast = robot_cfg["fasteners"]
    split_cfg = robot_cfg["split_joint"]
    boss_cfg = split_cfg["boss"]
    lip_cfg = split_cfg["alignment_lip"]
    hinge_cfg = robot_cfg["camera"]["hinge"]

    y_c = float(head["symmetry_y_mm"])
    x_split = float(split_cfg["split_x_mm"])
    seam_gap = float(split_cfg["seam_gap_mm"])

    front_cut = cq.Workplane("YZ").workplane(offset=-160.0).center(y_c, 510.0).rect(200.0, 180.0).extrude((x_split - seam_gap) + 160.0)
    rear_cut = cq.Workplane("YZ").workplane(offset=x_split + seam_gap).center(y_c, 510.0).rect(200.0, 180.0).extrude(140.0)

    print(f"[build] Splitting helmet at X = {x_split:.1f} mm (seam gap = {seam_gap*2:.2f} mm) ...")
    front = merged.intersect(front_cut)
    rear = merged.intersect(rear_cut)

    if lip_cfg.get("enabled", False):
        front = front.union(build_alignment_lip(lip_cfg, x_split, y_c, is_groove=False))
        rear = rear.cut(build_alignment_lip(lip_cfg, x_split, y_c, is_groove=True))

    # Add M2 sleeve bushing inside the existing Ø3.37 mm helmet hinge ear so M2 axle fits with zero slop!
    hx, hz = float(hinge_cfg["axis_x_mm"]), float(hinge_cfg["axis_z_mm"])
    ey0, ey1 = float(hinge_cfg["ear_y_min_mm"]), float(hinge_cfg["ear_y_max_mm"])
    bushing = (
        cq.Workplane("XZ")
        .workplane(offset=-ey1)  # Workplane('XZ') normal is -Y -> offset=-ey1 places face at Y=ey1
        .center(hx, hz)
        .circle(float(hinge_cfg["old_bore_dia_mm"]) * 0.5 + 0.05)
        .extrude(ey1 - ey0)
        .cut(
            cq.Workplane("XZ")
            .workplane(offset=-ey1 - 0.2)
            .center(hx, hz)
            .circle(float(fast["clearance_dia_mm"]) * 0.5)
            .extrude(ey1 - ey0 + 0.4)
        )
    )
    front = front.union(bushing)

    r_boss = float(boss_cfg["radius_mm"])
    f_len = float(boss_cfg["front_length_mm"])
    r_len = float(boss_cfg["rear_length_mm"])
    bolt_d = float(fast["clearance_dia_mm"])
    cb_d = float(fast["counterbore_dia_mm"])
    cb_depth = float(fast["counterbore_depth_mm"])
    ins_bore = float(fast["insert"]["bore_dia_mm"])
    ins_depth = float(fast["insert"]["pocket_depth_mm"])
    bolt_len = float(fast["lengths_mm"]["helmet_split"])

    bolts: list[cq.Workplane] = []
    inserts: list[cq.Workplane] = []
    bolt_proto = make_m2_bolt(bolt_len, fast)
    ins_proto = make_m2_insert(fast)

    boss_meta = []
    for loc in boss_cfg["locations"]:
        name = loc["name"]
        dy = float(loc["dy_mm"])
        y = y_c + dy
        z = float(loc["z_mm"])
        kind = loc["kind"]

        web_dy, web_dz = (0.0, -2.0) if kind == "top" else ((-2.2 if dy > 0 else 2.2), 0.0)

        f_boss = make_streamlined_boss(x_split - f_len, x_split - seam_gap, y, z, r_boss, web_dy, web_dz, taper_front=True)
        r_boss_s = make_streamlined_boss(x_split + seam_gap, x_split + r_len, y, z, r_boss, web_dy, web_dz, taper_front=False)
        front = front.union(f_boss)
        rear = rear.union(r_boss_s)

        # FRONT: blind heat-set insert pocket starting at split face (ZERO holes on exterior!)
        f_pocket = (
            cq.Workplane("YZ")
            .workplane(offset=x_split - ins_depth)
            .center(y, z)
            .circle(ins_bore * 0.5)
            .extrude(ins_depth + 0.4)
        )
        front = front.cut(f_pocket)

        # REAR: through-hole + flush counterbore on the REAR chamfered end (cap_len = 1.0)
        x_rear_face = x_split + r_len + 1.0
        r_thru = (
            cq.Workplane("YZ")
            .workplane(offset=x_split - 0.4)
            .center(y, z)
            .circle(bolt_d * 0.5)
            .extrude(r_len + 2.0)
        )
        r_cbore = (
            cq.Workplane("YZ")
            .workplane(offset=x_rear_face - cb_depth)
            .center(y, z)
            .circle(cb_d * 0.5)
            .extrude(cb_depth + 0.6)
        )
        rear = rear.cut(r_thru).cut(r_cbore)

        # Place real M2x12 bolt (head seated at x_rear_face - cb_depth, shaft going -X!)
        bolt_seat_x = x_rear_face - cb_depth
        bolts.append(place_x_part(bolt_proto, (bolt_seat_x, y, z), axis="-x"))
        # Place real brass M2 insert flush inside front split face (going -X!)
        inserts.append(place_x_part(ins_proto, (x_split - seam_gap, y, z), axis="-x"))

        boss_meta.append({"name": name, "y_mm": round(y, 2), "z_mm": z, "bolt_seat_x": round(bolt_seat_x, 2)})

    if not front.val().isValid() or not rear.val().isValid():
        raise RuntimeError("Split helmet B-Rep invalid!")

    return front, rear, bolts, inserts, {"x_split_mm": x_split, "bosses": boss_meta}


def build_camera_cover_and_case(
    robot_cfg: dict,
) -> tuple[cq.Workplane, cq.Workplane, list[cq.Workplane], list[cq.Workplane]]:
    """
    Create the press-fit + bolted `camera-cover` (matching user's purple reference images:
    rounded square bezel, lens aperture, top pry/release notch, stepped inner skirt,
    4 chamfered concentric PCB standoff bosses with flush M2 counterbores),
    update `camera-case` with rear M2 brass insert bosses + M2 hinge bushings,
    and generate the 5 camera fasteners (4x M2x12 cover + 1x M2x22 hinge) & 5 inserts!
    """
    cam = robot_cfg["camera"]
    cov = cam["cover"]
    hinge = cam["hinge"]
    fast = robot_cfg["fasteners"]

    yc = float(cam["center_y_mm"])
    zc = float(cam["center_z_mm"])
    x_rim = float(cam["case_front_rim_x_mm"])     # -110.59
    x_pcb_front = float(cam["pcb_front_x_mm"])    # -110.19
    x_case_back = float(cam["case_back_x_mm"])    # -107.09

    w_out = float(cov["face_thickness_mm"])       # 2.6
    shroud = float(cov["shroud_depth_mm"])        # 2.0
    x_cov_inner = x_rim - shroud                  # -112.59
    x_cov_front = x_cov_inner - w_out             # -115.19

    ow = float(cam["case_outer_width_mm"])        # 40.8
    oh = float(cam["case_outer_height_mm"])       # 40.8
    r_corner = float(cov["corner_radius_mm"])     # 2.2
    lens_bore = float(cov["lens_bore_dia_mm"])    # 15.0
    notch_w = float(cov["pry_notch_width_mm"])    # 10.0
    notch_d = float(cov["pry_notch_depth_mm"])    # 3.6
    hole_half = float(cam["hole_spacing_mm"]) * 0.5  # 17.0

    # 1) Outer rounded faceplate + hollow perimeter shroud clearing PCB SMD components
    face_plate = (
        cq.Workplane("YZ")
        .workplane(offset=x_cov_front)
        .center(yc, zc)
        .rect(ow, oh)
        .extrude(w_out)
        .edges("|X")
        .fillet(r_corner)
    )
    # Soft front chamfer/fillet on perimeter edges for sleek molded look
    try:
        face_plate = face_plate.edges("<X").fillet(float(cov["front_fillet_mm"]))
    except Exception:
        pass

    # Outer lip wrapping forward edge of case rim (matches stepped purple reference!)
    cav = float(cam["case_inner_cavity_mm"])
    clr = float(cov["skirt_clearance_mm"])
    skirt_od = cav - 2.0 * clr        # 38.4 mm snug press-fit inside 38.8 mm case cavity
    skirt_wall = float(cov["skirt_wall_mm"])
    skirt_id = skirt_od - 2.0 * skirt_wall
    skirt_d = float(cov["skirt_depth_mm"])

    skirt = (
        cq.Workplane("YZ")
        .workplane(offset=x_cov_inner)
        .center(yc, zc)
        .rect(skirt_od, skirt_od)
        .extrude(skirt_d)
        .edges("|X")
        .fillet(1.4)
        .cut(
            cq.Workplane("YZ")
            .workplane(offset=x_cov_inner - 0.2)
            .center(yc, zc)
            .rect(skirt_id, skirt_id)
            .extrude(skirt_d + 0.4)
            .edges("|X")
            .fillet(0.8)
        )
    )
    # Slight chamfer lead-in on inner edge of press-fit skirt
    cover = face_plate.union(skirt)

    # 2) Top pry/release notch (centered rectangular slot right at top rim so user can pop off!)
    pry_notch = (
        cq.Workplane("YZ")
        .workplane(offset=x_cov_front - 0.5)
        .center(yc, zc + oh * 0.5 - notch_d * 0.5 + 0.4)
        .rect(notch_w, notch_d + 0.8)
        .extrude(w_out + skirt_d + 1.5)
    )
    cover = cover.cut(pry_notch)

    # 3) Centered lens aperture
    lens_cut = (
        cq.Workplane("YZ")
        .workplane(offset=x_cov_front - 0.5)
        .center(yc, zc)
        .circle(lens_bore * 0.5)
        .extrude(w_out + skirt_d + 1.5)
    )
    cover = cover.cut(lens_cut)

    # 4) 4 concentric corner standoff bosses (chamfered tips!) + M2 through-holes + flush front counterbores
    standoff_d = float(cov["standoff_outer_dia_mm"])
    standoff_len = (x_pcb_front - 0.08) - x_cov_inner  # meets PCB front with 0.08 mm gap
    bolt_d = float(fast["clearance_dia_mm"])
    cb_d = float(fast["counterbore_dia_mm"])
    cb_depth = 2.2

    cam_case = cq.importers.importStep(str(REPO_ROOT / "cad/source_step/ov9732_camera_case.step")).translate((0, 1.62, 0))
    ins_bore = float(fast["insert"]["bore_dia_mm"])
    ins_depth = float(fast["insert"]["pocket_depth_mm"])
    bolt_12 = make_m2_bolt(float(fast["lengths_mm"]["camera_cover"]), fast)
    ins_proto = make_m2_insert(fast)

    bolts: list[cq.Workplane] = []
    inserts: list[cq.Workplane] = []

    for sy in (-1.0, 1.0):
        for sz in (-1.0, 1.0):
            hy = yc + sy * hole_half
            hz = zc + sz * hole_half

            # Standoff barrel on inside of cover with chamfered tip (just like purple reference image #4!)
            cyl = cq.Workplane("YZ").workplane(offset=x_cov_inner).center(hy, hz).circle(standoff_d * 0.5).extrude(standoff_len - 0.6)
            tip = (
                cq.Workplane("YZ")
                .workplane(offset=x_cov_inner + standoff_len - 0.6)
                .center(hy, hz)
                .circle(standoff_d * 0.5)
                .workplane(offset=0.6)
                .circle(standoff_d * 0.36)
                .loft()
            )
            cover = cover.union(cyl).union(tip)

            # Through-hole + front counterbore on cover
            c_thru = cq.Workplane("YZ").workplane(offset=x_cov_front - 0.5).center(hy, hz).circle(bolt_d * 0.5).extrude(w_out + standoff_len + 1.5)
            c_cb = cq.Workplane("YZ").workplane(offset=x_cov_front - 0.2).center(hy, hz).circle(cb_d * 0.5).extrude(cb_depth + 0.2)
            cover = cover.cut(c_thru).cut(c_cb)

            # Rear M2 heat-set insert boss on `camera-case` (X = -107.09 .. -101.0)
            boss_len = 6.0
            rear_boss = cq.Workplane("YZ").workplane(offset=x_case_back - 0.3).center(hy, hz).circle(2.85).extrude(boss_len + 0.3)
            rear_pocket = cq.Workplane("YZ").workplane(offset=x_case_back - 1.6).center(hy, hz).circle(ins_bore * 0.5).extrude(ins_depth + 1.6)
            rear_clear = cq.Workplane("YZ").workplane(offset=x_case_back - 2.0).center(hy, hz).circle(bolt_d * 0.5).extrude(2.2)
            cam_case = cam_case.union(rear_boss).cut(rear_clear).cut(rear_pocket)

            # Place M2x12 bolt (head seated at x_cov_front + cb_depth, shaft going +X!)
            bolts.append(place_x_part(bolt_12, (x_cov_front + cb_depth, hy, hz), axis="+x"))
            # Place brass M2 insert flush inside rear case boss (from x_case_back going +X)
            inserts.append(place_x_part(ins_proto, (x_case_back - 0.2, hy, hz), axis="+x"))

    # 5) Camera case hinge knuckles -> bush down to M2 clearance (left) + M2 brass insert pocket (right)
    hx, hz = float(hinge["axis_x_mm"]), float(hinge["axis_z_mm"])
    hy0, hy1 = float(hinge["y_min_mm"]), float(hinge["y_max_mm"])
    ey0, ey1 = float(hinge["ear_y_min_mm"]), float(hinge["ear_y_max_mm"])
    old_d = float(hinge["old_bore_dia_mm"])

    for ky0, ky1 in [(hy0, ey0 - 0.2), (ey1 + 0.2, hy1)]:
        kb = (
            cq.Workplane("XZ")
            .workplane(offset=-ky1)
            .center(hx, hz)
            .circle(old_d * 0.5 + 0.05)
            .extrude(ky1 - ky0)
        )
        cam_case = cam_case.union(kb)
    # Left knuckle through-hole Ø2.3 mm
    cam_case = cam_case.cut(
        cq.Workplane("XZ")
        .workplane(offset=-(ey0 + 0.5))
        .center(hx, hz)
        .circle(bolt_d * 0.5)
        .extrude(ey0 - hy0 + 1.5)
    )
    # Right knuckle: Ø2.3 mm clear lead + Ø3.2 × 4.8 mm M2 brass insert pocket from inner face
    cam_case = cam_case.cut(
        cq.Workplane("XZ")
        .workplane(offset=-(hy1 + 0.5))
        .center(hx, hz)
        .circle(bolt_d * 0.5)
        .extrude(hy1 - ey1 + 1.0)
    )
    cam_case = cam_case.cut(
        cq.Workplane("XZ")
        .workplane(offset=-(ey1 + 5.0))
        .center(hx, hz)
        .circle(ins_bore * 0.5)
        .extrude(5.2)
    )

    # Place M2x22 hinge axle bolt entering from left (Y = hy0, going +Y!) + brass insert in right knuckle!
    bolt_22 = make_m2_bolt(float(fast["lengths_mm"]["camera_hinge"]), fast)
    bolts.append(place_x_part(bolt_22, (hx, hy0, hz), axis="+y"))
    inserts.append(place_x_part(ins_proto, (hx, ey1 + 0.4, hz), axis="+y"))

    if not cover.val().isValid() or not cam_case.val().isValid():
        raise RuntimeError("Camera cover/case B-Rep invalid!")

    return cover, cam_case, bolts, inserts


def orient_for_print(part: cq.Workplane) -> cq.Workplane:
    bb = part.val().BoundingBox()
    return part.translate((-(bb.xmin + bb.xmax) / 2.0, -(bb.ymin + bb.ymax) / 2.0, -bb.zmin))


def shape_to_trimesh(shape: cq.Workplane, tol: float = 0.08, ang: float = 0.14) -> trimesh.Trimesh:
    tmp = REPO_ROOT / "cad/.tmp_mesh.stl"
    cq.exporters.export(shape, str(tmp), tolerance=tol, angularTolerance=ang)
    m = trimesh.load(str(tmp))
    tmp.unlink(missing_ok=True)
    return m


def export_single_glb(shape: cq.Workplane, path: Path, rgba: list[int], rough=0.40, metal=0.10, orient_flat=False) -> None:
    s = orient_for_print(shape) if orient_flat else shape
    m = shape_to_trimesh(s, 0.08, 0.14)
    m.apply_translation(-m.centroid)
    m.apply_transform([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1]])
    m.visual = trimesh.visual.TextureVisuals(
        material=trimesh.visual.material.PBRMaterial(name=path.stem, baseColorFactor=rgba, roughnessFactor=rough, metallicFactor=metal)
    )
    sc = trimesh.Scene()
    sc.add_geometry(m, node_name=path.stem)
    path.parent.mkdir(parents=True, exist_ok=True)
    sc.export(str(path))


def main() -> None:
    parser = argparse.ArgumentParser(description="RoboGaze parametric CadQuery builder (v4)")
    parser.add_argument("--robot", default="unitree_g1")
    parser.add_argument("--servo", default="sts3215")
    parser.add_argument("--skip-step", action="store_true")
    args = parser.parse_args()

    t0 = time.time()
    robot_cfg = load_yaml(REPO_ROOT / f"cad/configs/robots/{args.robot}.yaml")
    servo_cfg = load_yaml(REPO_ROOT / f"cad/configs/servos/{args.servo}.yaml")
    print(f"[build] Robot: {robot_cfg['display_name']} | Servo: {servo_cfg['display_name']} | Fasteners: M2 DIN 912 + brass inserts")

    merged, latch = build_ov9732_helmet_with_latch(robot_cfg)
    front, rear, h_bolts, h_inserts, split_meta = split_helmet_and_add_hinge_bushing(merged, robot_cfg)
    cover, cam_case, c_bolts, c_inserts = build_camera_cover_and_case(robot_cfg)
    cam_pcb = cq.importers.importStep(str(REPO_ROOT / "cad/source_step/ov9732_camera.step")).translate((0, 1.62, 0))

    all_bolts = h_bolts + c_bolts
    all_inserts = h_inserts + c_inserts

    out_dir = REPO_ROOT / "hardware/head/ov9732"
    step_dir = out_dir / "step"
    stl_dir = out_dir / "stl"
    glb_dir = out_dir / "glb"
    for d in (step_dir, stl_dir, glb_dir):
        d.mkdir(parents=True, exist_ok=True)

    exp = robot_cfg["export"]
    # Export print-ready STLs
    cq.exporters.export(orient_for_print(front), str(stl_dir / "helmet-front.stl"), tolerance=float(exp["stl_tolerance"]), angularTolerance=float(exp["stl_angular_tolerance"]))
    cq.exporters.export(orient_for_print(rear), str(stl_dir / "helmet-rear.stl"), tolerance=float(exp["stl_tolerance"]), angularTolerance=float(exp["stl_angular_tolerance"]))
    # Orient camera cover flat on its outer front face (rotate Y 90°) for clean zero-support printing!
    cq.exporters.export(orient_for_print(cover.rotate((0, 0, 0), (0, 1, 0), -90)), str(stl_dir / "camera-cover.stl"), tolerance=float(exp["stl_tolerance"]), angularTolerance=float(exp["stl_angular_tolerance"]))
    cq.exporters.export(orient_for_print(cam_case.rotate((0, 0, 0), (0, 1, 0), 90)), str(stl_dir / "camera-case.stl"), tolerance=float(exp["stl_tolerance"]), angularTolerance=float(exp["stl_angular_tolerance"]))
    print("[build] Exported print-ready STLs: helmet-front, helmet-rear, camera-cover, camera-case")

    if not args.skip_step:
        cq.exporters.export(front, str(step_dir / "helmet-front.step"))
        cq.exporters.export(rear, str(step_dir / "helmet-rear.step"))
        cq.exporters.export(cover, str(step_dir / "camera-cover.step"))
        cq.exporters.export(cam_case, str(step_dir / "camera-case.step"))

        asm = cq.Assembly()
        asm.add(front, name="helmet_front", color=cq.Color(0.10, 0.38, 0.53))
        asm.add(rear, name="helmet_rear", color=cq.Color(0.16, 0.54, 0.62))
        asm.add(cam_case, name="camera_case", color=cq.Color(0.91, 0.53, 0.15))
        asm.add(cam_pcb, name="ov9732_camera", color=cq.Color(0.14, 0.16, 0.18))
        asm.add(cover, name="camera_cover", color=cq.Color(0.38, 0.22, 0.64))
        for idx, b in enumerate(all_bolts):
            asm.add(b, name=f"m2_bolt_{idx+1}", color=cq.Color(0.75, 0.78, 0.82))
        for idx, ins in enumerate(all_inserts):
            asm.add(ins, name=f"m2_insert_{idx+1}", color=cq.Color(0.84, 0.67, 0.24))
        asm.export(str(step_dir / "helmet.step"))
        print("[build] Exported full STEPs including all 9 M2 bolts & 9 brass inserts!")

    # Export standalone GLBs for preview
    export_single_glb(cover, glb_dir / "camera-cover.glb", [98, 56, 164, 255], rough=0.35, metal=0.05)

    # Convert meshes once for GLBs + clearance checks
    m_head = trimesh.load(str(REPO_ROOT / "cad/source_step/g1_head_ref.stl"))
    m_front = shape_to_trimesh(front, float(exp["glb_tolerance"]), float(exp["glb_angular_tolerance"]))
    m_rear = shape_to_trimesh(rear, float(exp["glb_tolerance"]), float(exp["glb_angular_tolerance"]))
    m_case = shape_to_trimesh(cam_case, 0.08, 0.14)
    m_cam = shape_to_trimesh(cam_pcb, 0.08, 0.14)
    m_cov = shape_to_trimesh(cover, 0.06, 0.12)
    m_h_bolts = [shape_to_trimesh(b, 0.04, 0.15) for b in h_bolts]
    m_h_ins = [shape_to_trimesh(i, 0.04, 0.15) for i in h_inserts]
    m_c_bolts = [shape_to_trimesh(b, 0.04, 0.15) for b in c_bolts]
    m_c_ins = [shape_to_trimesh(i, 0.04, 0.15) for i in c_inserts]

    # Legacy helmet.stl synced to assembled pair
    comb = trimesh.util.concatenate([m_front, m_rear])
    comb.apply_translation([
        -(comb.bounds[0][0] + comb.bounds[1][0]) * 0.5,
        -(comb.bounds[0][1] + comb.bounds[1][1]) * 0.5,
        -comb.bounds[0][2],
    ])
    comb.export(str(stl_dir / "helmet.stl"))

    # Clearance checks
    yc = float(robot_cfg["head"]["symmetry_y_mm"])
    rear_sl = trimesh.intersections.mesh_plane(m_rear, [0, 1, 0], [0, yc, 0]).reshape(-1, 3)
    head_sl = trimesh.intersections.mesh_plane(m_head, [0, 1, 0], [0, yc, 0]).reshape(-1, 3)
    latch_pts = rear_sl[(rear_sl[:, 0] > 42) & (rear_sl[:, 0] < 60) & (rear_sl[:, 2] < 480)]
    shelf_pts = head_sl[(head_sl[:, 0] > 42) & (head_sl[:, 0] < 60) & (head_sl[:, 2] > 474) & (head_sl[:, 2] < 482)]
    latch_clr = float(shelf_pts[:, 2].min() - latch_pts[:, 2].max())

    head_tree = cKDTree(m_head.vertices)
    boss_clr = {}
    for loc in robot_cfg["split_joint"]["boss"]["locations"]:
        d, _ = head_tree.query([float(robot_cfg["split_joint"]["split_x_mm"]), yc + float(loc["dy_mm"]), float(loc["z_mm"])])
        boss_clr[loc["name"]] = round(float(d - float(robot_cfg["split_joint"]["boss"]["radius_mm"])), 2)

    # Helper to build Y-up glTF scenes
    rot = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1]], dtype=float)

    def add_mesh(sc, name, mesh, rgba, rough, metal, offset, center):
        m = mesh.copy()
        m.apply_translation(np.array(offset) - center)
        m.apply_transform(rot)
        m.visual = trimesh.visual.TextureVisuals(
            material=trimesh.visual.material.PBRMaterial(name=name, baseColorFactor=rgba, roughnessFactor=rough, metallicFactor=metal)
        )
        sc.add_geometry(m, node_name=name)

    def make_scene(include_head=True, explode=False) -> trimesh.Scene:
        sc = trimesh.Scene()
        center = np.array([0.0, yc, 495.0]) if include_head else np.array([-8.0, yc, 512.0])
        fo = (-22, 0, 18) if explode else (0, 0, 0)
        ro = (42, 0, 0) if explode else (0, 0, 0)
        hbo = (62, 0, 0) if explode else (0, 0, 0)
        hio = (10, 0, 18) if explode else (0, 0, 0)
        co = (-22, 0, 18) if explode else (0, 0, 0)
        covo = (-64, 0, 18) if explode else (0, 0, 0)
        cbo_f = (-80, 0, 18) if explode else (0, 0, 0)
        cam_o = (-42, 0, 18) if explode else (0, 0, 0)
        cio = (-14, 0, 18) if explode else (0, 0, 0)
        hinge_bo = (0, -24, 0) if explode else (0, 0, 0)
        hinge_io = (0, 20, 0) if explode else (0, 0, 0)

        if include_head:
            add_mesh(sc, "unitree_g1_head", m_head, [198, 203, 210, 255], 0.55, 0.15, (0, 0, 0), center)
        add_mesh(sc, "ov9732_helmet_front", m_front, [26, 98, 134, 255], 0.40, 0.10, fo, center)
        add_mesh(sc, "ov9732_helmet_rear_latch", m_rear, [42, 138, 158, 255], 0.40, 0.10, ro, center)
        add_mesh(sc, "ov9732_camera_case", m_case, [232, 134, 38, 255], 0.38, 0.05, co, center)
        add_mesh(sc, "ov9732_camera", m_cam, [32, 36, 42, 255], 0.35, 0.35, cam_o, center)
        add_mesh(sc, "ov9732_camera_cover", m_cov, [98, 56, 164, 255], 0.32, 0.06, covo, center)

        for i, bm in enumerate(m_h_bolts):
            add_mesh(sc, f"m2x12_helmet_bolt_{i+1}", bm, [186, 192, 200, 255], 0.22, 0.90, hbo, center)
        for i, im in enumerate(m_h_ins):
            add_mesh(sc, f"m2_helmet_insert_{i+1}", im, [218, 174, 62, 255], 0.25, 0.88, hio, center)
        for i in range(4):
            add_mesh(sc, f"m2x12_cover_bolt_{i+1}", m_c_bolts[i], [186, 192, 200, 255], 0.22, 0.90, cbo_f, center)
            add_mesh(sc, f"m2_cover_insert_{i+1}", m_c_ins[i], [218, 174, 62, 255], 0.25, 0.88, cio, center)
        add_mesh(sc, "m2x22_hinge_bolt", m_c_bolts[4], [186, 192, 200, 255], 0.22, 0.90, (co[0] + hinge_bo[0], hinge_bo[1], co[2]), center)
        add_mesh(sc, "m2_hinge_insert", m_c_ins[4], [218, 174, 62, 255], 0.25, 0.88, (co[0] + hinge_io[0], hinge_io[1], co[2]), center)
        return sc

    make_scene(include_head=False, explode=False).export(str(glb_dir / "helmet.glb"))
    for p in (glb_dir / "ov9732_assembly_g1.glb", REPO_ROOT / "docs/assets/ov9732_assembly_g1.glb"):
        p.parent.mkdir(parents=True, exist_ok=True)
        make_scene(include_head=True, explode=False).export(str(p))
    make_scene(include_head=True, explode=True).export(str(glb_dir / "ov9732_exploded_g1.glb"))

    # Also build close-up GLB of ONLY the camera stack (case + OV9732 + cover + 5 bolts + 5 inserts)
    sc_cam = trimesh.Scene()
    cc = np.array([-109.0, yc, 548.0])
    add_mesh(sc_cam, "camera_case", m_case, [232, 134, 38, 255], 0.38, 0.05, (0, 0, 0), cc)
    add_mesh(sc_cam, "ov9732_camera", m_cam, [32, 36, 42, 255], 0.35, 0.35, (-14, 0, 0), cc)
    add_mesh(sc_cam, "camera_cover", m_cov, [98, 56, 164, 255], 0.32, 0.06, (-30, 0, 0), cc)
    for i in range(4):
        add_mesh(sc_cam, f"cover_bolt_{i+1}", m_c_bolts[i], [186, 192, 200, 255], 0.22, 0.90, (-44, 0, 0), cc)
        add_mesh(sc_cam, f"cover_insert_{i+1}", m_c_ins[i], [218, 174, 62, 255], 0.25, 0.88, (12, 0, 0), cc)
    add_mesh(sc_cam, "hinge_bolt", m_c_bolts[4], [186, 192, 200, 255], 0.22, 0.90, (0, -14, 0), cc)
    add_mesh(sc_cam, "hinge_insert", m_c_ins[4], [218, 174, 62, 255], 0.25, 0.88, (0, 14, 0), cc)
    sc_cam.export(str(glb_dir / "camera_stack_exploded.glb"))

    f_vol = float(front.val().Volume())
    r_vol = float(rear.val().Volume())
    cov_vol = float(cover.val().Volume())
    case_vol = float(cam_case.val().Volume())
    total_vol = f_vol + r_vol + cov_vol + case_vol
    report = {
        "robot": args.robot,
        "servo": args.servo,
        "version": "v4_m2_standardized_with_cover",
        "build_time_s": round(time.time() - t0, 2),
        "brep_valid": bool(front.val().isValid() and rear.val().isValid() and cover.val().isValid() and cam_case.val().isValid()),
        "fasteners": {
            "helmet_split": "4x M2 x 12 mm DIN 912 (rear -> front) + 4x M2 brass heat-set inserts",
            "camera_cover_pcb": "4x M2 x 12 mm DIN 912 (front -> rear) + 4x M2 brass heat-set inserts",
            "camera_hinge": "1x M2 x 22 mm DIN 912 (through 23.6 mm hinge) + 1x M2 brass heat-set insert",
            "total_bolts": len(all_bolts),
            "total_inserts": len(all_inserts),
        },
        "volumes_mm3": {
            "helmet_front": round(f_vol, 1),
            "helmet_rear": round(r_vol, 1),
            "camera_cover": round(cov_vol, 1),
            "camera_case": round(case_vol, 1),
            "total_printed": round(total_vol, 1),
        },
        "estimated_pla_mass_g": round(total_vol * 1.24 / 1000.0, 1),
        "estimated_petg_mass_g": round(total_vol * 1.27 / 1000.0, 1),
        "latch_shelf_clearance_mm": round(latch_clr, 2),
        "boss_min_clearance_to_g1_mm": boss_clr,
        "split": split_meta,
    }
    report_path = REPO_ROOT / "cad/build_report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
