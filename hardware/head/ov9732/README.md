# Head mount — OV9732 (v3 Two-Piece Bolted + Rear Latch)

Two-piece helmet mount for an **OV9732** USB camera on the Unitree G1 EDU head.

Updated for **Issue #1** following the same proven 2-piece architecture as `zed-mini` and `zed-mini-neck-2dof`, split at **`X = 17.0 mm`** so the **rear latch** can hook cleanly underneath the G1 skull from behind without colliding during installation. Features **4 sleek recessed M3 fairings** (counterbored front + brass heat-set inserts rear) and a **hidden internal self-aligning crown lip**.

Built reproducibly in Python + CadQuery via [`cad/build.py`](../../../cad/build.py) and [`cad/configs/robots/unitree_g1.yaml`](../../../cad/configs/robots/unitree_g1.yaml).

| File | Use |
| --- | --- |
| [`stl/helmet-front.stl`](stl/helmet-front.stl) | Print-ready front dome (camera brow + recessed M3 counterbores + crown lip) |
| [`stl/helmet-rear.stl`](stl/helmet-rear.stl) | Print-ready rear shell with integrated **rear latch** + M3 insert pockets |
| [`stl/helmet.stl`](stl/helmet.stl) | Combined reference mesh (both halves assembled) |
| [`step/helmet-front.step`](step/helmet-front.step) | Editable B-Rep CAD solid — front half |
| [`step/helmet-rear.step`](step/helmet-rear.step) | Editable B-Rep CAD solid — rear half with latch |
| [`step/helmet.step`](step/helmet.step) | Full 2-piece CAD assembly (STEP) |
| [`glb/ov9732_assembly_g1.glb`](glb/ov9732_assembly_g1.glb) | Assembled PBR 3D model on Unitree G1 EDU head (web viewer) |
| [`glb/ov9732_exploded_g1.glb`](glb/ov9732_exploded_g1.glb) | Exploded 2-piece installation preview |

See [`../ASSEMBLY.md`](../ASSEMBLY.md) for mounting instructions, fasteners, and clearance verification.
