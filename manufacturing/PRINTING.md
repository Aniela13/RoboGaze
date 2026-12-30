# 3D Printing Guide — RoboGaze

Recommended slicer parameters, material choices, and strength-orientation notes for printing the RoboGaze mounts cleanly.

> Baseline parameters below were extracted directly from the tested Bambu Studio project files in this repo (`hardware/head/zed-mini/print/cover.3mf` and `hardware/head/zed-mini-neck-2dof/print/twist-head-mounts.3mf`).

---

## Slicer Settings Summary

| Parameter | Structural (Rear Latch, Servos, Clamps) | Shells / Covers (Esthetic) | Tested `.3mf` Baseline |
| --- | --- | --- | --- |
| **Material** | **PETG** (recommended for flex/fatigue) | PLA / PLA+ | PLA |
| **Nozzle** | 0.4 mm | 0.4 mm | 0.4 mm (Bambu Lab A1 mini) |
| **Layer Height** | 0.20 mm (0.16 mm for snap latches) | 0.20 mm | 0.20 mm |
| **Wall Loops (Perimeters)** | **4 walls** (~1.6 mm skin) | 2–3 walls | 2 walls |
| **Top / Bottom Shells** | 5 top / 4 bottom | 5 top / 3 bottom | 5 top / 3 bottom |
| **Infill** | 25–30% Gyroid | 15% Grid / Gyroid | 15% Grid |
| **Supports** | Tree (auto), *build plate only* when possible | Tree (auto) | Tree (auto) |
| **Brim** | Outer brim 5 mm (if bed adhesion marginal) | None / Auto | Auto |

---

## Reference Plates (`.3mf`)

| Plate / Project | Location | Estimated Filament & Time |
| --- | --- | --- |
| ZED Mini cover plate (`cover.3mf`) | [`hardware/head/zed-mini/print/cover.3mf`](../hardware/head/zed-mini/print/cover.3mf) | Includes `cap.stl`, `cover.stl`, `joint.stl`, `zed-twist.stl` |
| ZED Mini 2-DOF twist plate | [`hardware/head/zed-mini-neck-2dof/print/twist-head-mounts.3mf`](../hardware/head/zed-mini-neck-2dof/print/twist-head-mounts.3mf) | **145.48 g** (48.00 m PLA, incl. supports) · **~7 h 05 m** on A1 mini |
| OV9732 helmet v2 (`helmet.stl`) | [`hardware/head/ov9732/stl/helmet.stl`](../hardware/head/ov9732/stl/helmet.stl) | **~65–75 g** estimated at 15% infill (105.3 g PLA / 107.8 g PETG solid B-Rep) |

> **Note:** Pre-oriented `.3mf` plates for the updated OV9732 helmet (`manufacturing/plates_3mf/plate_01_structural_petg.3mf` and `plate_02_shell_pla.3mf`) can be saved directly from OrcaSlicer or Bambu Studio after importing `hardware/head/ov9732/stl/helmet.stl`.

---

## Strength & Orientation Notes

- **OV9732 helmet (`helmet.stl`):** Print **upright (dome up)** so tree supports touch only the underside and never mar the outer cosmetic finish. Because the curved **rear latch hook** extends inward at the base, enable **Tree (auto)** supports and increase wall loops to **4** around the rear lower edge (`Z = 0–20 mm` height modifier in OrcaSlicer/Bambu Studio).
- **Servo brackets & wrist links:** Orient parts so **layer lines run perpendicular to the primary bending/torque direction** and keep cylindrical servo-horn/hinge bores parallel to the print bed where possible for crisp circularity without warping.
- **Tolerances:** The OV9732 rear latch provides **~1.26 mm** nominal vertical clearance under the G1 EDU skull shelf (`Z = 477.5 mm`). If your printer over-extrudes the first 3 layers on support interfaces, lightly file the inner lip with a flat needle file before test-fitting.
- **Post-processing:** Always test-fit the rear hook on a powered-off G1 head first and verify cables have clean slack outside the latch zone.
