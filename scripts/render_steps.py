#!/usr/bin/env python3
"""
Generate consistent studio renders using F3D CLI (no Blender required).

Renders:
  - OV9732 updated helmet with rear latch (isometric, side, rear, underside)
  - OV9732 mounted on Unitree G1 EDU head (isometric, side, rear)
  - Exploded / installation preview views for hardware/head/ASSEMBLY.md

Usage:
    python scripts/render_steps.py
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def find_f3d() -> str:
    found = shutil.which("f3d")
    if found:
        return found
    local_bin = Path.home() / ".local/bin/f3d"
    if local_bin.exists():
        return str(local_bin)
    raise RuntimeError("f3d binary not found in PATH or ~/.local/bin/f3d")


def render_view(
    f3d_bin: str,
    model: Path,
    output: Path,
    *,
    resolution: str = "1280,860",
    camera_direction: str = "-1,0.5,-1",
    camera_view_up: str = "0,1,0",
    bg: str = "0.96,0.97,0.98",
    color: str | None = None,
    grid: bool = False,
    axis: bool = False,
    edges: bool = False,
    light_intensity: float = 1.3,
) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        f3d_bin,
        str(model),
        f"--output={output}",
        f"--resolution={resolution}",
        f"--background-color={bg}",
        f"--camera-direction={camera_direction}",
        f"--camera-view-up={camera_view_up}",
        f"--light-intensity={light_intensity}",
        "--ambient-occlusion=true",
        "--anti-aliasing=true",
        "--tone-mapping=true",
        "--filename=false",
        "--metadata=false",
        "--verbose=quiet",
    ]
    if grid:
        cmd.append("--grid=true")
    else:
        cmd.append("--grid=false")
    if axis:
        cmd.append("--axis=true")
    else:
        cmd.append("--axis=false")
    if edges:
        cmd.append("--edges=true")
    if color is not None:
        cmd.append(f"--color={color}")
        cmd.append("--roughness=0.38")
        cmd.append("--metallic=0.08")

    subprocess.run(cmd, check=True)
    print(f"[render] Saved {output.relative_to(REPO_ROOT)} ({output.stat().st_size/1024:.0f} KB)")


def main() -> None:
    f3d_bin = find_f3d()
    print(f"[render] Using F3D: {f3d_bin}")

    part_glb = REPO_ROOT / "hardware/head/ov9732/glb/helmet.glb"
    asm_glb = REPO_ROOT / "hardware/head/ov9732/glb/ov9732_assembly_g1.glb"
    exp_glb = REPO_ROOT / "hardware/head/ov9732/glb/ov9732_exploded_g1.glb"
    cov_glb = REPO_ROOT / "hardware/head/ov9732/glb/camera-cover.glb"
    cam_exp_glb = REPO_ROOT / "hardware/head/ov9732/glb/camera_stack_exploded.glb"
    out_dir = REPO_ROOT / "docs/media/renders/head-ov9732-v2"

    # Camera cover standalone (front + back showing pry notch, skirt, chamfered standoffs!)
    for fname, cam_dir in [
        ("camera_cover_front.png", "1.0,-0.32,-0.55"),
        ("camera_cover_back.png", "-1.0,-0.35,-0.55"),
    ]:
        render_view(
            f3d_bin,
            cov_glb,
            out_dir / fname,
            camera_direction=cam_dir,
            camera_view_up="0,1,0",
            bg="0.96,0.97,0.98",
            light_intensity=1.45,
        )

    # Exploded camera stack close-up (cover + M2x12 + PCB + case + inserts + hinge M2x22)
    render_view(
        f3d_bin,
        cam_exp_glb,
        out_dir / "camera_stack_exploded.png",
        camera_direction="0.72,-0.35,-0.92",
        camera_view_up="0,1,0",
        bg="0.96,0.97,0.98",
        light_intensity=1.45,
    )

    # Standalone 2-piece helmet pair (preserving distinct front/rear/cover/bolt/insert PBR colors!)
    part_views = [
        ("helmet_isometric.png", "0.7,-0.45,-1.0"),
        ("helmet_side.png", "0.0,0.0,-1.0"),
        ("helmet_rear.png", "-1.0,-0.22,-0.25"),
        ("helmet_under.png", "0.4,0.95,-0.55"),
    ]
    for fname, cam_dir in part_views:
        render_view(
            f3d_bin,
            part_glb,
            out_dir / fname,
            camera_direction=cam_dir,
            camera_view_up="0,1,0",
            bg="0.96,0.97,0.98",
            light_intensity=1.4,
        )

    # Exploded 2-piece installation sequence on Unitree G1 EDU head
    for fname, cam_dir in [
        ("g1_exploded_iso.png", "0.78,-0.32,-0.98"),
        ("g1_exploded_side.png", "0.0,0.0,-1.0"),
    ]:
        render_view(
            f3d_bin,
            exp_glb,
            out_dir / fname,
            camera_direction=cam_dir,
            camera_view_up="0,1,0",
            bg="0.96,0.97,0.98",
            light_intensity=1.4,
        )

    # Full OV9732 + rear latch mounted on Unitree G1 EDU head (Y-up GLB)
    asm_views = [
        ("g1_isometric.png", "0.85,-0.35,-0.95"),
        ("g1_side.png", "0.0,0.0,-1.0"),
        ("g1_rear_latch_closeup.png", "-1.0,-0.12,-0.35"),
        ("g1_front.png", "1.0,-0.12,0.12"),
    ]
    for fname, cam_dir in asm_views:
        render_view(
            f3d_bin,
            asm_glb,
            out_dir / fname,
            camera_direction=cam_dir,
            camera_view_up="0,1,0",
            bg="0.96,0.97,0.98",
            light_intensity=1.4,
        )

    # High-impact hero banner render for README.md (assets/)
    hero_path = REPO_ROOT / "assets/hero_ov9732_g1.png"
    render_view(
        f3d_bin,
        asm_glb,
        hero_path,
        resolution="1600,900",
        camera_direction="0.88,-0.32,-0.92",
        camera_view_up="0,1,0",
        bg="0.95,0.96,0.98",
        light_intensity=1.45,
    )


if __name__ == "__main__":
    main()
