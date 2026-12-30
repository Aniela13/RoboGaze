# Head Mount Assembly Guide — RoboGaze

Step-by-step guide to prepare, assemble, and mount the **RoboGaze head kits** onto the **Unitree G1 EDU**, featuring the updated **v3 two-piece OV9732 helmet with integrated rear latch (Issue #1)**.

> **Interactive 3D view:** Open [`docs/index.html`](../../docs/index.html) (GitHub Pages) to orbit, zoom, and inspect hotspots directly in the browser.

---

## 1. Quick Parts & Hardware List

Full specifications, links, and estimated filament weights live in [`manufacturing/BOM.md`](../../manufacturing/BOM.md) (generated from `manufacturing/bom.csv`).

### OV9732 Fixed Head Mount (v3 — 2-Piece Bolted + Rear Latch)
| Qty | Part | File / Link |
| :---: | --- | --- |
| 1 | Front helmet shell (`helmet-front`) | [`ov9732/stl/helmet-front.stl`](ov9732/stl/helmet-front.stl) · [`step/helmet-front.step`](ov9732/step/helmet-front.step) |
| 1 | Rear helmet shell w/ rear latch (`helmet-rear`) | [`ov9732/stl/helmet-rear.stl`](ov9732/stl/helmet-rear.stl) · [`step/helmet-rear.step`](ov9732/step/helmet-rear.step) |
| 1 | OV9732 camera front case | [`wrist/ov9732/stl/camera-case.stl`](../wrist/ov9732/stl/camera-case.stl) |
| 1 | OV9732 USB camera module (38 × 38 mm) | See [BOM](../../manufacturing/BOM.md) |
| **4** | **M3 × 14 mm socket head screw (DIN 912)** | Recessed inside the 4 sleek front fairings (hidden head) |
| **4** | **M3 × 4–5 mm brass heat-set insert (OD 4.6–5.0 mm)** | Pressed into rear fairing pockets (`Ø4.0 × 6.0 mm`) |
| 4 | M2 × 6 mm screws | PCB to front camera case |
| 1 | M3 × 8 mm screw + nut (optional) | Front tilt hinge tab |
| 1 | 1–2 mm EVA foam strip (optional) | Vibration damping inside crown |

### ZED Mini / 2-DOF Neck (reference)
- **ZED Mini Fixed:** [`zed-mini/stl/cap.stl`](zed-mini/stl/cap.stl), [`cover.stl`](zed-mini/stl/cover.stl) (*tapa*), [`joint.stl`](zed-mini/stl/joint.stl) — same 2-piece bolted principle with **4× M3 screws + heat-set inserts**.
- **ZED Mini 2-DOF Neck:** adds **2× Feetech STS3215** serial bus servos + **1× Waveshare Serial Bus Servo Adapter** (verified in `G1 EDU ZED mini twist.step`).

---

## 2. Print Preparation

1. **Recommended material:** PETG (preferred for rear latch durability) or PLA+. Print both halves with **4 wall loops** around the bolt fairings and rear latch (`manufacturing/PRINTING.md`).
2. **Support removal:** Remove tree supports from the **curved rear latch groove** (`helmet-rear.stl`) and verify the beveled `1.6 mm` lead-in ramp is smooth and free of elephant's foot.
3. **Install 4× M3 brass heat-set inserts:** Using a soldering iron at **220–240 °C**, press one M3 insert squarely into each of the **4 mating pockets** on the split face of `helmet-rear.stl` (`X = 17.0 mm`). Stop flush with the flat split face so both halves seat tightly with zero gap.
4. **Dry-fit the alignment lip:** Confirm the hidden curved crown lip on `helmet-front.stl` slides smoothly into the matching recess in `helmet-rear.stl`.

---

## 3. Camera Installation & Cable Routing

1. Fasten the **OV9732** PCB inside the front camera case using 4× M2 × 6 mm screws.
2. Attach the camera case to the front hinge tab of `helmet-front.stl` and set downward pitch (typically 15°–30° for picking tasks).
3. Route the **USB cable** gently along the **inner side channel** toward the rear neck cutout — **keep the cable completely clear of the rear latch shelf (`Z = 477.5 mm`) and the 4 bolt bosses**. Leave ~30 mm of strain-relief slack.

---

## 4. Mounting the 2-Piece Helmet onto the Unitree G1 EDU

Because the **rear latch hooks under the back of the skull**, a single rigid piece cannot drop straight down onto the G1 head. The 2-piece split solves this cleanly:

<p align="center">
  <img src="../../docs/media/renders/head-ov9732-v2/g1_exploded_iso.png" width="48%" alt="Exploded 2-piece OV9732 installation on Unitree G1 EDU">
  <img src="../../docs/media/renders/head-ov9732-v2/g1_exploded_side.png" width="48%" alt="Side view of front drop-on and rear horizontal slide-on">
</p>

1. **Lower `helmet-front` from above:** Seat the front dome gently down over the top/front of the Unitree G1 EDU head.
2. **Slide `helmet-rear` in from behind:** Slide the rear shell horizontally from the back (`+X → −X`) so the curved **rear latch hook** engages **~14 mm beneath the flat underside of the G1 skull (`Z = 477.5 mm`)** while the top crown guides smoothly onto the hidden alignment lip.
3. **Bolt together with 4× M3 × 14 mm screws:** Insert the 4 socket head screws from the front into the **recessed counterbores** (heads sit flush/hidden inside the streamlined fairings!) and tighten evenly with a **2.5 mm Allen key** until snug. Do not over-torque against PETG/PLA.

<p align="center">
  <img src="../../docs/media/renders/head-ov9732-v2/g1_isometric.png" width="48%" alt="Assembled 2-piece OV9732 on Unitree G1 EDU">
  <img src="../../docs/media/renders/head-ov9732-v2/g1_side.png" width="48%" alt="Side profile showing low-profile bolt fairings and rear latch">
</p>

---

## 5. Clearance & Cross-Section Verification

<p align="center">
  <img src="../../docs/media/renders/head-ov9732-v2/split_joint_section.png" width="96%" alt="Split plane Y-Z and side boss cross-section verification">
</p>

<p align="center">
  <img src="../../docs/media/renders/head-ov9732-v2/rear_latch_section.png" width="96%" alt="Rear latch cross-section verification against G1 skull">
</p>

- **Boss clearance to G1 skull** (`cad/build_report.json`): `6.75–7.66 mm` minimum clearance on all 4 fairings — zero interference.
- **Rear latch clearance:** `1.26 mm` nominal sliding gap under the `Z = 477.5 mm` G1 rear skull ledge.
- **Camera separation:** `134.1 mm` between rear latch and OV9732 PCB/lens.

---

## 6. On-Robot Fit Check Video (15–30 s)

> **Pending user clip:** Record a short 15–30 s smartphone video showing `helmet-front` lowering onto the G1, `helmet-rear` sliding horizontally into place with the rear latch hooking under the skull, and tightening the 4 recessed M3 screws. Drag and drop the `.mp4` into an Issue #1 comment on GitHub and paste the URL here before closing `#1`.

- Video link: *(pending upload after physical print test)*
