# RoboGaze

**Open-source camera rigs for humanoids without head pan/tilt — starting with the Unitree G1 EDU.**

Egocentric and wrist vision for embodied AI. Print, remix, contribute.

<p align="center">
  <img src="assets/hero_ov9732_g1.png" width="76%" alt="RoboGaze OV9732 v2 head mount with integrated rear latch on Unitree G1 EDU">
</p>

<p align="center">
  <a href="https://aniela13.github.io/RoboGaze/"><strong>🌐 Interactive 3D Viewer</strong></a>
  ·
  <a href="hardware/head/ASSEMBLY.md">Assembly Guide</a>
  ·
  <a href="manufacturing/BOM.md">BOM</a>
  ·
  <a href="manufacturing/PRINTING.md">Printing Guide</a>
  ·
  <a href="hardware/README.md">Hardware Kits</a>
  ·
  <a href="LICENSE">MIT License</a>
</p>

---

## About

This is an **open-source hardware** project: printable mounts so more people can build, remix, and contribute.

The first kits were designed for **[What Bimanuals Can Do? (WBCD 2026)](https://wbcdcompetition.github.io/)**, held with **ICRA 2026** in Vienna. With **NONHUMAN**, the team placed **1st** in **Track 1: Logistics Picking**.

Many research humanoids ship with a **fixed dummy head** — cameras and LiDAR bolted to the torso, **0 neck DoF**. RoboGaze starts on the **Unitree G1 EDU** and is meant to grow into the same class of robots: add an egocentric camera, a 2-DoF neck, or a wrist view without waiting for a factory head joint.

---

## Platforms

### Supported now

| Robot | Neck / head DoF (stock) | Kits |
| --- | --- | --- |
| **Unitree G1 EDU** | 0 (fixed head) | Head: OV9732, ZED Mini, ZED Mini 2-DoF neck · Wrist: OV9732 |

### Next robots (no stock head pan/tilt)

Same problem as the G1: useful arms, almost no gaze. Profiles and mounts are planned in this order — YAML under `cad/configs/` plus a kit folder when a print is ready.

| Robot | Why it fits | Status |
| --- | --- | --- |
| **Unitree H1 / H1-2** | Same family as G1: documented **0 head DoF**, larger dummy head | Next |
| **Fourier N1** | G1-class platform with **no head joint** in published specs | Planned |
| **Other 0-neck humanoids** | Research platforms whose cameras sit on a fixed skull or torso | Open to profiles |

Robots that already ship a pan/tilt neck (for example Unitree R1, Booster T1) are a lower priority: the gap this repo fills is **adding gaze where the OEM did not**.

Want a robot on this list? Open an issue with a head STEP (or mesh), camera, and a photo of the skull.

---

## What's New — Issue #1 (OV9732 v3: 2-Piece Bolted + Rear Latch)

The fixed **OV9732** head mount now uses the same **2-piece split architecture** as `zed-mini` and `zed-mini-neck-2dof` (`helmet-front.stl` + `helmet-rear.stl`), adding an integrated, reinforced **rear latch** with **4 sleek recessed M3 fairings** and a **hidden internal self-aligning crown lip** — generated reproducibly with **Python + CadQuery**:

```bash
python cad/build.py --robot unitree_g1 --servo sts3215
python scripts/render_steps.py
python scripts/generate_bom.py
```

- Lower `helmet-front` from above, slide `helmet-rear` horizontally from behind so the rear latch hooks under the G1 skull (`Z = 477.5 mm`), and fasten with **4× M3×14 mm** socket head screws + brass heat-set inserts — **no tape required**.
- Boss clearance to the Unitree G1 EDU skull: **`6.75–7.66 mm`** on all 4 fairings; rear latch clearance: **`1.26 mm`** nominal.
- Full instructions and cross-sections in [`hardware/head/ASSEMBLY.md`](hardware/head/ASSEMBLY.md).

---

## Demos

### G1 with RoboGaze

On-robot look at the head and wrist camera mounts.

https://github.com/Aniela13/Unitree-Head-Mount/blob/main/docs/media/videos/g1.mp4

<video src="docs/media/videos/g1.mp4" width="720" controls>
  <a href="docs/media/videos/g1.mp4">Download g1.mp4</a>
</video>

### Exploded view

Assembly preview of the Unitree / mount stack.

https://github.com/Aniela13/Unitree-Head-Mount/blob/main/docs/media/videos/unitree_exploded_view_preview.mp4

<video src="docs/media/videos/unitree_exploded_view_preview.mp4" width="720" controls>
  <a href="docs/media/videos/unitree_exploded_view_preview.mp4">Download unitree_exploded_view_preview.mp4</a>
</video>

If a player does not show up in the README, open the files above on GitHub — both play in the browser.

---

## Kits

### 1. Head mounts — Unitree G1 EDU

Three head kits, same robot, different cameras and motion:

| Kit | Camera | Motion | Print & CAD files |
| --- | --- | --- | --- |
| **Helmet (v2 Rear Latch)** | OV9732 | Fixed | [`hardware/head/ov9732`](hardware/head/ov9732) |
| **ZED Mini** | ZED Mini | Fixed | [`hardware/head/zed-mini`](hardware/head/zed-mini) |
| **ZED Mini Neck** | ZED Mini | **2 DOF** (2× STS3215 servos) | [`hardware/head/zed-mini-neck-2dof`](hardware/head/zed-mini-neck-2dof) |

### 2. Wrist mounts — Unitree G1 EDU

OV9732 housing and clamp for **wrist-centric** views on the G1 arm.

Print + STEP: [`hardware/wrist/ov9732`](hardware/wrist/ov9732)

Each kit publishes **STL**, **STEP**, and (where useful) **GLB** so the CAD is as open as the prints.

---

## Renders & views

### Head — OV9732 (v3 2-Piece + Rear Latch, F3D renders)

<p align="center">
  <img src="docs/media/renders/head-ov9732-v2/g1_exploded_iso.png" width="48%" alt="OV9732 v3 exploded 2-piece assembly on Unitree G1 EDU">
  <img src="docs/media/renders/head-ov9732-v2/g1_side.png" width="48%" alt="OV9732 v3 assembled side view showing M3 fairings and rear latch">
</p>
<p align="center">
  <img src="docs/media/renders/head-ov9732-v2/helmet_isometric.png" width="48%" alt="OV9732 v3 2-piece helmet isometric">
  <img src="docs/media/renders/head-ov9732-v2/helmet_side.png" width="48%" alt="OV9732 v3 side profile across split plane">
</p>

### Head — ZED Mini (fixed)

<p align="center">
  <img src="docs/media/renders/zed-mini/isometric.png" width="48%" alt="ZED Mini head mount isometric">
  <img src="docs/media/renders/zed-mini/front.png" width="48%" alt="ZED Mini head mount front">
</p>
<p align="center">
  <img src="docs/media/renders/zed-mini/side.png" width="48%" alt="ZED Mini head mount side">
  <img src="docs/media/renders/zed-mini/profile.png" width="48%" alt="ZED Mini head mount profile">
</p>

### Head — ZED Mini with 2-DOF neck

<p align="center">
  <img src="docs/media/renders/zed-mini-neck-2dof/isometric.png" width="48%" alt="ZED Mini 2-DOF neck isometric">
  <img src="docs/media/renders/zed-mini-neck-2dof/isometric-back.png" width="48%" alt="ZED Mini 2-DOF neck isometric back">
</p>
<p align="center">
  <img src="docs/media/renders/zed-mini-neck-2dof/side.png" width="48%" alt="ZED Mini 2-DOF neck side">
</p>

---

## Repository layout

```text
RoboGaze/
├── README.md                 # Overview, platforms, renders, links
├── assets/                   # Hero render for README
├── cad/
│   ├── source_step/          # Compact extracted STEP bases (published)
│   ├── configs/              # Robot & servo YAML profiles (unitree_g1, sts3215, xl330)
│   └── build.py              # Reproducible CadQuery builder
├── scripts/
│   ├── render_steps.py       # Automated F3D studio renderer
│   └── generate_bom.py       # Generates BOM.md from bom.csv
├── manufacturing/
│   ├── bom.csv               # Single source of truth for BOM
│   ├── BOM.md                # Auto-generated BOM table
│   └── PRINTING.md           # Slicer settings & orientation notes
├── docs/                     # GitHub Pages
│   ├── index.html            # Interactive <model-viewer> 3D viewer
│   ├── assets/               # Optimized GLB for web viewer
│   ├── assembly/             # Step-by-step visual manual
│   └── media/                # Videos & renders grouped by kit
└── hardware/
    ├── head/
    │   ├── ASSEMBLY.md       # Step-by-step mounting guide
    │   ├── ov9732/           # STL, STEP, GLB with rear latch
    │   ├── zed-mini/         # Cap, rear cover (tapa), joint, .3mf
    │   └── zed-mini-neck-2dof/
    └── wrist/
        └── ov9732/           # Wrist clamp + camera case + STEP
```

---

## Contributing

Issues and pull requests are welcome: new robot/servo YAML profiles, camera variants, `.3mf` print plates, BOM updates, or photos of your print on a G1 (or another 0-neck humanoid).

1. Fork the repo
2. Keep new parts under `hardware/<location>/<camera>/` (and profiles under `cad/configs/`)
3. Commit **STEP + STL** with the kit; regenerate renders with `python scripts/render_steps.py` and BOM with `python scripts/generate_bom.py`
4. Open a PR with a short description and a photo if you printed it

---

## License

[MIT](LICENSE) — use, remix, and ship these designs. Attribution is appreciated.

Not affiliated with Unitree Robotics, Stereolabs, Fourier, or IEEE/ICRA. Unitree G1, Unitree H1, and ZED Mini are trademarks of their owners.

---

## Credits

- **Author:** [Aniela](https://github.com/Aniela13)
- **Competition team:** NONHUMAN — 1st place, WBCD 2026 Track 1 (Logistics Picking) @ ICRA 2026, Vienna
- **First supported robot:** Unitree G1 EDU
