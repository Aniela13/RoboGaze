# Plan de Mejoras y Resolución de Issue #1 — GazeG1

> **Uso en el repositorio local (Continuidad entre sesiones):**
> Guarda este archivo en la raíz de tu repo (`PLAN.md`). Al terminar cada tarea, marca `[x]` y actualiza el bloque **Estado Actual**. Al iniciar una nueva sesión, solo comparte este archivo y pide continuar desde **"Siguiente tarea inmediata"**.

## Estado Actual (Actualizar al cerrar cada sesión)

* **Fase activa:** Etapa 1 — Issue #1 casi lista (pendiente prueba física + video real en G1 y cierre de `#1`), más bases de Etapa 2, BOM, `PRINTING.md`, CadQuery (`cad/`) y GitHub Pages (`docs/`).
* **Siguiente tarea inmediata:** Imprimir `hardware/head/ov9732/stl/helmet.stl`, probar el *rear latch* en el Unitree G1 EDU, grabar video corto (15–30 s), subirlo a Issue #1, enlazarlo en `hardware/head/ASSEMBLY.md`, activar GitHub Pages desde `/docs` y cerrar Issue #1 con `Closes #1`.
* **Bloqueos / Notas:** Todo el flujo CAD y renderizado funciona 100% en local con `.venv` (Python 3.12 + CadQuery 2.8.0) y F3D 4.0.1 (sin Onshape ni Blender). Los archivos `.step` originales de >130 MB en `hardware/STEPS/` están excluidos en `.gitignore` para no romper el límite de GitHub.

## 1. Issue #1: OV9732 Rear Latch + Guía de Montaje (Etapa 1)

**Contexto:** El diseño `hardware/head/ov9732` no incluye el *rear latch* que sí tiene `zed-mini/stl/cover.stl`, y falta documentación clara sobre cómo fijar el cabezal al Unitree G1.

### Checklist de ejecución

* [x] **Actualizar el diseño CAD en local (Python + CadQuery):**
  * [x] Importar los `.step` base en CadQuery (`cad/source_step/ov9732_helmet_base.step` y `cad/source_step/zed_rear_latch_base.step`).
  * [x] Alinear usando las referencias de la cabeza del Unitree G1 (`symmetry_y_mm: 278.45`, `helmet_y_align_shift_mm: 1.62`) y unir mediante operación booleana (`.union(...)`) con relleno estructural interno en la junta (`seam_filler`) y rampa/chaflán curvo (`1.6 mm`) en el borde de entrada del gancho.
  * [x] Verificar que no haya colisiones con el PCB ni con el cable de la cámara OV9732 (`latch_to_camera_x_distance_mm: 134.09`, `latch_shelf_clearance_mm: 1.26`).
  * [x] Revisar mediante vista de sección (`docs/media/renders/head-ov9732-v2/rear_latch_section.png`) el espesor de pared (`~4.2–5.5 mm` sólido, sin huecos internos) y el chaflán de entrada.
  * [x] Exportar `.step`, `.stl` y `.glb` actualizados en `hardware/head/ov9732/` directamente desde CadQuery (`cad/build.py`).
* [x] **Crear la guía de montaje inicial (`hardware/head/ASSEMBLY.md`):**
  * [x] Lista rápida de piezas y tornillería (enlazada al BOM).
  * [x] Preparación: insertos térmicos y limpieza de soportes en el *latch*.
  * [x] Instalación de la cámara (OV9732 / ZED Mini) y ruteo de cables para evitar pellizcos.
  * [x] Paso a paso visual con renders generados por **F3D** y sección transversal.
* [ ] **Grabar video corto (15–30 s):**
  * Video real con celular mostrando el encaje y el clic del *latch* en la cabeza del G1.
  * Subir el `.mp4` arrastrándolo a un comentario de GitHub y pegar el enlace en `hardware/head/ASSEMBLY.md`.
* [ ] **Cerrar la issue** mediante PR o commit con `Closes #1` (tras confirmar la prueba física).

## 2. Portada Interactiva y Renders de Estudio Gratis (sin Blender ni Higgsfield)

### Capa 1: `README.md` (impacto inmediato)

* [x] **Instalar F3D (Fast 3D Viewer)** en local (`~/.local/bin/f3d`, v4.0.1) para generar renders PBR limpios desde Python (`scripts/render_steps.py`).
* [x] **Render de portada y vistas clave:** generados automáticamente (`assets/hero_ov9732_g1.png` y `docs/media/renders/head-ov9732-v2/*.png`).
* [ ] **Video corto en bucle (`.mp4`):** grabar rotación/demo breve desde `<model-viewer>` o clip real del mecanismo moviéndose.
* [x] **Botón destacado** justo debajo del banner apuntando al visor 3D interactivo en GitHub Pages.

### Capa 2: GitHub Pages (`/docs`)

* [ ] Activar GitHub Pages en la configuración del repo apuntando a `/docs` (rama `main`).
* [x] Integrar **`<model-viewer>`** (`docs/index.html`) con `docs/assets/ov9732_assembly_g1.glb` (0.55 MB) y vistas rápidas.
* [x] Añadir **hotspots interactivos** sobre el *rear latch*, la cámara OV9732, la carcasa del casco y la referencia de cabeza del Unitree G1 EDU.

## 3. Escalado Multi-Robot con Python y CadQuery

### Fase 1: Híbrida (implementada)

* [x] Guardar los `.step` base extraídos en `cad/source_step/` (compactos, 34 MB total).
* [x] Importarlos localmente en CadQuery (`cad/build.py`).
* [x] Parametrizar el perfil de *rear latch* y holguras en YAML (`cad/configs/robots/unitree_g1.yaml`).

### Fase 2: 100% Paramétrica en CadQuery

* [x] Crear perfiles base de robots y servos (`cad/configs/robots/unitree_g1.yaml`, `cad/configs/servos/sts3215.yaml`, `cad/configs/servos/xl330.yaml`).
* [x] Implementar CLI generador (`cad/build.py --robot unitree_g1 --servo sts3215`).
* [ ] Añadir perfiles para otros robots y cunas 100% paramétricas de servos (ej. `xl330`).
* [ ] **Automatización con GitHub Actions:** compilar `.step`/`.stl`/`.glb` al crear un *tag* o *release*.

## 4. BOM y Camillas de Impresión (`.3mf`)

### Bill of Materials (BOM)

* [x] Fuente única en `manufacturing/bom.csv` y generador `scripts/generate_bom.py` → `manufacturing/BOM.md`.
* [x] Columnas: *Componente, Categoría, Cantidad, Especificación/Variante, Kit, Link de referencia, Notas*.
* [x] Sección de **herramientas necesarias** y **peso estimado de filamento**.

### Camillas listas para imprimir (`PRINTING.md`)

* [ ] Exportar placas pre-orientadas para el casco OV9732 v2 en **OrcaSlicer** / **Bambu Studio** (`manufacturing/plates_3mf/plate_01_structural_petg.3mf` y `plate_02_shell_pla.3mf`).
* [x] Documentar en `manufacturing/PRINTING.md` parámetros reales extraídos de `cover.3mf` / `twist-head-mounts.3mf` y notas clave de orientación/resistencia.

## 5. Segunda Etapa: Manual de Ensamblaje Interactivo (Renders Limpios)

* [x] **Paleta de materiales GazeG1** integrada en `cad/build.py` (cabeza G1 gris, casco azul petróleo, carcasa cámara ámbar, óptica grafito).
* [x] **Renders estáticos automáticos con F3D:** `scripts/render_steps.py`.
* [x] **Página de manual paso a paso en `/docs/assembly/index.html`** con tarjetas de paso, chips de tornillería y verificación de sección.
* [ ] Extender `docs/assembly/` a los kits `zed-mini`, `zed-mini-neck-2dof` y `wrist/ov9732` (y añadir visores `<model-viewer>` o clips por paso si se desea).

## Resultados de Verificación CAD (`cad/build_report.json` — v3 2 piezas)

| Métrica | Valor |
| --- | --- |
| Arquitectura | 2 piezas (`helmet-front` + `helmet-rear`) cortadas en `X = 17.0 mm` |
| Uniones | 4× M3×14 mm DIN 912 empotrados (*counterbore* Ø5.8 mm) + 4× insertos M3 + pestaña interna de alineación |
| Sólidos B-Rep válidos (`isValid()`) | `true` (`1` sólido frontal + `1` sólido trasero) |
| Volumen total | `87,043.5 mm³` (`front`: `50,467.0`, `rear`: `36,576.4`, *latch*: `12,502.4 mm³`) |
| Holgura *rear latch* bajo repisa trasera del G1 (`Z=477.5 mm`) | `1.26 mm` nominal |
| Holgura mínima de los 4 pernos vs cabeza del G1 | `6.75–7.66 mm` (sin colisiones) |
| Distancia *rear latch* ↔ cámara OV9732 | `134.09 mm` |
