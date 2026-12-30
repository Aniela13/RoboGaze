# Bill of Materials (BOM) — RoboGaze

> Auto-generated from [`bom.csv`](bom.csv) by [`scripts/generate_bom.py`](../scripts/generate_bom.py). Edit `bom.csv` and re-run the script to update this table.

## Components & Fasteners

| Component | Category | Qty | Spec / Variant | Kit | Reference | Notes |
| --- | --- | :---: | --- | --- | --- | --- |
| OV9732 USB Camera Module | Camera | 1 | OV9732 720p/1080p USB board (38x38 mm) | `head/ov9732` | [Link](https://www.amazon.com/s?k=OV9732+USB+camera+38x38) | Mounted in front camera case; leave USB cable strain relief slack |
| OV9732 Helmet — Front Shell (v3) | 3D Printed | 1 | PETG or PLA+ (~40-45 g printed / 62 g solid) | `head/ov9732` | [`hardware/head/ov9732/stl/helmet-front.stl`](../hardware/head/ov9732/stl/helmet-front.stl) | Lowered from above; recessed M3 counterbores + hidden crown alignment lip |
| OV9732 Helmet — Rear Shell + Rear Latch (v3) | 3D Printed | 1 | PETG or PLA+ (~30-35 g printed / 45 g solid) | `head/ov9732` | [`hardware/head/ov9732/stl/helmet-rear.stl`](../hardware/head/ov9732/stl/helmet-rear.stl) | Slides horizontally from behind; integrated rear latch (Issue #1); tree supports |
| OV9732 Camera Case (Front) | 3D Printed | 1 | PLA or PETG (~5 g) | `head/ov9732` | [`hardware/wrist/ov9732/stl/camera-case.stl`](../hardware/wrist/ov9732/stl/camera-case.stl) | Match M2/M2.5 standoffs to board holes |
| ZED Mini Stereo Camera | Camera | 1 | Stereolabs ZED Mini | `head/zed-mini / zed-mini-neck-2dof` | [Link](https://www.stereolabs.com/products/zed-mini) | Fixed cap or 2-DOF neck mount |
| ZED Mini Cap + Rear Cover (Latch) | 3D Printed | 1 | PLA (~145 g total for twist plate w/ supports) | `head/zed-mini` | [`hardware/head/zed-mini/print/cover.3mf`](../hardware/head/zed-mini/print/cover.3mf) | Includes cap.stl, cover.stl (tapa), joint.stl (junta) |
| Feetech STS3215 Servo | Actuator | 2 | STS3215 12V Serial Bus Servo (30 kg·cm) | `head/zed-mini-neck-2dof` | [Link](https://www.feetechrc.com/) | Verified from G1 EDU ZED mini twist.step (STS3215_03a) |
| Waveshare Serial Bus Servo Adapter | Electronics | 1 | USB-C / 3-pin Molex driver board | `head/zed-mini-neck-2dof` | [Link](https://www.waveshare.com/bus-servo-adapter-a.htm) | Mounts in top cover box on helmet |
| M3 x 14 mm Socket Head Screw | Fastener | 4 | DIN 912 / ISO 4762 stainless | `head/ov9732` | [Link](https://www.mcmaster.com/) | Joins helmet-front & helmet-rear via recessed counterbores |
| M3 x 8 mm Socket Head Screw | Fastener | 4 | DIN 912 / ISO 4762 stainless | `head/zed-mini` | [Link](https://www.mcmaster.com/) | Joins cap.stl & cover.stl ears; horn attachment |
| M3 Heat-Set Threaded Insert | Fastener | 4 | M3 x 4–5 mm OD 4.6-5.0 mm brass | `head/ov9732 / head/zed-mini` | [Link](https://www.mcmaster.com/) | Pressed into rear split-face pockets (Ø4.0 x 6.0 mm) |
| M2.5 x 6 mm Screw | Fastener | 4 | ISO 4762 / pan head | `head/zed-mini-neck-2dof` | [Link](https://www.mcmaster.com/) | Servo bracket mounting (STS3215) |
| M2 x 6 mm Screw | Fastener | 4 | Self-tapping or machine screw | `head/ov9732 / wrist/ov9732` | [Link](https://www.mcmaster.com/) | Secures OV9732 PCB inside camera case |
| EVA Foam Strip (optional) | Accessory | 1 | 1-2 mm adhesive foam, ~100 mm | `head/ov9732` | [Link](https://www.amazon.com/s?k=2mm+adhesive+EVA+foam) | Optional vibration damping inside helmet crown |
| Velcro / Zip-Tie Strap (optional) | Accessory | 1 | 10 mm wide x 250 mm | `head/ov9732` | [Link](https://www.amazon.com/s?k=10mm+velcro+cable+tie) | Optional secondary retention via side slots |

## Required Tools

| Tool | Qty | Specification | Notes |
| --- | :---: | --- | --- |
| Soldering Iron (with insert tip) | 1 | Temperature-controlled (220-240 °C) | For M3 brass heat-set inserts |
| Allen / Hex Key Set | 1 | M1.5, M2.0, M2.5, M3.0 | Assembly fasteners |
| Flush Cutters & Deburring Tool | 1 | Standard 3D print cleanup | Clean tree supports inside rear latch groove cleanly |

## Estimated Filament Weight

| Kit | Material | Estimated Weight | Source |
| --- | --- | --- | --- |
| `head/ov9732` (helmet v2 + rear latch) | PETG / PLA+ | ~65–75 g (15% infill, 3–4 walls) / ~105–108 g solid B-Rep | `cad/build_report.json` |
| `head/zed-mini` / `zed-mini-neck-2dof` plate | PLA (incl. tree supports) | **145.48 g** (48.00 m, ~7 h 05 m on Bambu Lab A1 mini) | `hardware/head/zed-mini-neck-2dof/print/twist-head-mounts.3mf` |
