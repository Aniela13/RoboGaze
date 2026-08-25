# GazeG1

**Open-source camera rigs for the Unitree G1 EDU — egocentric and wrist vision for embodied AI.**

<p align="center">
  <img src="docs/media/renders/zed-mini-neck-2dof/isometric.png" width="72%" alt="GazeG1 ZED Mini 2-DOF neck mount on Unitree G1">
</p>

<p align="center">
  <a href="https://github.com/Aniela13/Unitree-Head-Mount/blob/main/docs/media/videos/g1.mp4">On the robot</a>
  ·
  <a href="https://github.com/Aniela13/Unitree-Head-Mount/blob/main/docs/media/videos/unitree_exploded_view_preview.mp4">Exploded view</a>
  ·
  <a href="hardware/README.md">Hardware kits</a>
  ·
  <a href="LICENSE">MIT License</a>
</p>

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

| Kit | Camera | Motion | Print files |
| --- | --- | --- | --- |
| **Helmet** | OV9732 | Fixed | [`hardware/head/ov9732`](hardware/head/ov9732) |
| **ZED Mini** | ZED Mini | Fixed | [`hardware/head/zed-mini`](hardware/head/zed-mini) |
| **ZED Mini Neck** | ZED Mini | **2 DOF** (two servos, simulated neck) | [`hardware/head/zed-mini-neck-2dof`](hardware/head/zed-mini-neck-2dof) |

### 2. Wrist mounts for Unitree G1 EDU

OV9732 housing and clamp for **wrist-centric** views on the G1 arm.

Print + STEP: [`hardware/wrist/ov9732`](hardware/wrist/ov9732)

---

## Renders & views

### Head — OV9732 (fixed)

<p align="center">
  <img src="docs/media/renders/head-ov9732/isometric.png" width="48%" alt="OV9732 head mount isometric">
  <img src="docs/media/renders/head-ov9732/front.png" width="48%" alt="OV9732 head mount front">
</p>
<p align="center">
  <img src="docs/media/renders/head-ov9732/side.png" width="48%" alt="OV9732 head mount side">
  <img src="docs/media/renders/head-ov9732/back.png" width="48%" alt="OV9732 head mount back">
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
hardware/
  head/
    ov9732/                 # 1a. helmet for OV9732
    zed-mini/               # 1b. cap for ZED Mini
    zed-mini-neck-2dof/     # 1c. ZED Mini + two servos
  wrist/
    ov9732/                 # 2. wrist clamp + camera case
docs/media/
  videos/                   # g1.mp4 · exploded view
  renders/                  # views grouped by kit
```

Each kit folder has `stl/` (print), and `print/` or `step/` when a slicer project or CAD export exists. File names are kebab-case; the original Spanish part names are listed in each kit README.

---

## Contributing

Issues and pull requests are welcome: new camera variants, print-orientation notes, STEP sources, BOM for the servos, or photos of your print on a G1.

1. Fork the repo
2. Keep new parts under `hardware/<location>/<camera>/`
3. Drop renders or photos in `docs/media/` next to the matching kit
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
