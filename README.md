# GazeG1

**Open-source camera rigs for the Unitree G1 EDU — egocentric and wrist vision for embodied AI.**

<p align="center">
  <img src="assets/hero_ov9732_g1.png" width="76%" alt="GazeG1 OV9732 v2 head mount with integrated rear latch on Unitree G1 EDU">
</p>

<p align="center">
  <a href="https://aniela13.github.io/GazeG1/"><strong>🌐 Interactive 3D Viewer</strong></a>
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

## About

This project is **mine**, and it is **open source** so more people can build, remix, and contribute.

I designed these mounts for the **[What Bimanuals Can Do? (WBCD 2026)](https://wbcdcompetition.github.io/)** competition, held with **ICRA 2026** in Vienna. Together with **NONHUMAN**, we took **1st place** in **Track 1: Logistics Picking**.

The hardware exists to make **egocentric (head)** and **wrist** camera views practical on the G1 — the kind of viewpoints embodied-AI stacks actually train and teleoperate from.

> Este repositorio es mío y es open source para que más personas puedan contribuir. Lo diseñé para WBCD en ICRA, donde junto a NONHUMAN obtuvimos el primer puesto. Facilita vistas egocéntricas y de muñeca para embodied AI.

---

## Demos

### G1 with GazeG1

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

## Two contributions

### 1. Head mounts for Unitree G1 EDU

Three head kits, same robot, different cameras and motion:

| Kit | Camera | Motion | Print & CAD files |
| --- | --- | --- | --- |
| **Helmet (v2 Rear Latch)** | OV9732 | Fixed | [`hardware/head/ov9732`](hardware/head/ov9732) |
| **ZED Mini** | ZED Mini | Fixed | [`hardware/head/zed-mini`](hardware/head/zed-mini) |
| **ZED Mini Neck** | ZED Mini | **2 DOF** (2× STS3215 servos) | [`hardware/head/zed-mini-neck-2dof`](hardware/head/zed-mini-neck-2dof) |

### 2. Wrist mounts for Unitree G1 EDU

OV9732 housing and clamp for **wrist-centric** views on the G1 arm.

Print + STEP: [`hardware/wrist/ov9732`](hardware/wrist/ov9732)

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
GazeG1/
├── PLAN.md                   # Living roadmap and Issue #1 checklist
├── README.md                 # Overview, F3D renders, links to 3D viewer & docs
├── assets/                   # Hero render for README
├── cad/
│   ├── source_step/          # Compact extracted STEP bases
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
│   ├── assembly/             # Step-by-step visual manual (Stage 2)
│   └── media/                # Videos & renders grouped by kit
└── hardware/
    ├── head/
    │   ├── ASSEMBLY.md       # Step-by-step mounting guide (Issue #1)
    │   ├── ov9732/           # Updated v2 .step, .stl, .glb with rear latch
    │   ├── zed-mini/         # Cap, rear cover (tapa), joint, .3mf
    │   └── zed-mini-neck-2dof/
    └── wrist/
        └── ov9732/           # Wrist clamp + camera case + STEP
```

---

## Contributing

Issues and pull requests are welcome: new robot/servo YAML profiles, camera variants, `.3mf` print plates, BOM updates, or photos of your print on a G1.

1. Fork the repo
2. Keep new parts under `hardware/<location>/<camera>/` (and profiles under `cad/configs/`)
3. Regenerate renders with `python scripts/render_steps.py` and BOM with `python scripts/generate_bom.py`
4. Open a PR with a short description and a photo if you printed it

---

## License

[MIT](LICENSE) — use, remix, and ship these designs. Attribution is appreciated.

Not affiliated with Unitree Robotics, Stereolabs, or IEEE/ICRA. Unitree G1 and ZED Mini are trademarks of their owners.

---

## Credits

- **Author:** [Aniela](https://github.com/Aniela13)
- **Competition team:** NONHUMAN — 1st place, WBCD 2026 Track 1 (Logistics Picking) @ ICRA 2026, Vienna
- **Robot:** Unitree G1 EDU
