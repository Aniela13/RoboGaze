# Plan de Mejoras y Resolución de Issue #1 — GazeG1

> **Uso en el repositorio local (Continuidad entre sesiones):**
> Guarda este archivo en la raíz de tu repo (ej. `PLAN.md`). Al terminar cada tarea, marca `[x]` y actualiza el bloque **Estado Actual**. Al iniciar una nueva sesión (cuando recuperes tokens), solo comparte este archivo y pide continuar desde **"Siguiente tarea inmediata"**.

## Estado Actual (Actualizar al cerrar cada sesión)

* **Fase activa:** Etapa 1 — Issue #1 (OV9732 Rear Latch + `ASSEMBLY.md`)
* **Siguiente tarea inmediata:** Importar los `.step` de `ov9732` y `zed-mini` en un script local de CadQuery para integrar el *rear latch*.
* **Bloqueos / Notas:** Ninguno. Todo el flujo CAD y renderizado se trabaja 100% en local con Python, CadQuery y F3D (sin Onshape ni Blender).

## 1. Issue #1: OV9732 Rear Latch + Guía de Montaje (Etapa 1)

**Contexto:** El diseño `hardware/head/ov9732` no incluye el *rear latch* que sí tiene `zed-mini/stl/cover.stl`, y falta documentación clara sobre cómo fijar el cabezal al Unitree G1.

### Checklist de ejecución

* [ ] **Actualizar el diseño CAD en local (Python + CadQuery):**
  * Importar los `.step` base en CadQuery (`cq.importers.importStep(...)`) o modelar el *rear latch* paramétricamente reutilizando la geometría de `zed-mini`.
  * Alinear usando las referencias de la cabeza del Unitree G1 y unir mediante operación booleana (`.union(...)`).
  * Verificar que no haya colisiones con el PCB ni con el cable de la cámara OV9732.
  * Revisar en el slicer (vista de sección) el espesor de pared y añadir un chaflán/fillet (`.fillet(...)`) en la base del gancho para evitar fracturas al imprimir.
  * Exportar `.step`, `.stl` y `.glb` actualizados en `hardware/head/ov9732/` directamente desde CadQuery.
* [ ] **Crear la guía de montaje inicial (`hardware/head/ASSEMBLY.md`):**
  * Lista rápida de piezas y tornillería (enlazada al BOM).
  * Preparación: insertos térmicos y limpieza de soportes en el *latch*.
  * Instalación de la cámara (OV9732 / ZED Mini) y ruteo de cables para evitar pellizcos.
  * Paso a paso visual (renders generados con **F3D** o fotos reales) mostrando cómo encaja el frente y traba el *rear latch* en el G1.
* [ ] **Grabar video corto (15–30 s):**
  * Video real con celular mostrando el encaje y el clic del *latch* en la cabeza del G1 (o captura de pantalla del visor `<model-viewer>` / PyVista).
  * Subir el `.mp4` arrastrándolo a un comentario de GitHub y pegar el enlace en `ASSEMBLY.md`.
* [ ] **Cerrar la issue** mediante PR o commit con `Closes #1`.

## 2. Portada Interactiva y Renders de Estudio Gratis (sin Blender ni Higgsfield)

Dado que GitHub no permite ejecutar JavaScript ni WebGL dentro del `README.md`, la estrategia combina renders limpios automatizados en el README con una portada interactiva en **GitHub Pages**.

### Capa 1: `README.md` (impacto inmediato)

* [ ] **Instalar F3D (Fast 3D Viewer)** en local para generar renders PBR con iluminación de estudio (HDRI) y sombras suaves directo desde la terminal o desde Python (`subprocess`).
* [ ] **Render de portada y vistas clave:** generar automáticamente las imágenes del ensamblaje completo y vista explosionada desde los `.glb`/`.step` exportados por CadQuery.
* [ ] **Video corto en bucle (`.mp4`):** grabar una rotación/demo breve desde `<model-viewer>` o un clip real del mecanismo moviéndose y alojarlo en GitHub para el `README.md` (más ligero y nítido que un GIF).
* [ ] **Botón destacado** justo debajo del banner apuntando al visor 3D interactivo en GitHub Pages.

### Capa 2: GitHub Pages (`/docs`)

* [ ] Configurar GitHub Pages desde la carpeta `/docs`.
* [ ] Integrar **`<model-viewer>`** (Google, gratis y open-source) con el archivo `.glb` del ensamblaje y un mapa de iluminación HDRI de estudio.
* [ ] Añadir **hotspots interactivos** sobre los servos, cámaras y el *rear latch* para mostrar especificaciones al hacer clic.

## 3. Escalado Multi-Robot con Python y CadQuery (*Vibemodeling* local)

Centralizar todo el diseño en **Python + CadQuery** permite versionar la geometría con Git, automatizar renders y soportar tanto el Unitree G1 como otros robots y distintos tamaños de servos.

### Fase 1: Híbrida (rápida)

* [ ] Guardar los `.step` base actuales en `cad/source_step/`.
* [ ] Importarlos localmente en CadQuery (`cq.importers.importStep(...)`).
* [ ] Parametrizar únicamente los **adaptadores de acople** (cuello/base según el robot) y las **cunas de servos** (para servos actuales o microservos).

### Fase 2: 100% Paramétrica en CadQuery

* [ ] Crear perfiles de robots en `cad/configs/robots/*.yaml` (patrón de tornillos, diámetro de base, holguras, salida de cables).
* [ ] Crear perfiles de servos en `cad/configs/servos/*.yaml` (dimensiones del cuerpo, posición del eje/*horn*, distancia entre orejas, tornillería).
* [ ] Implementar un script generador (`cad/build.py`) con CadQuery:

  ```bash
  python cad/build.py --robot unitree_g1 --servo xl330
  ```

* [ ] **Automatización con GitHub Actions:** al crear un *tag* o *release*, ejecutar CadQuery automáticamente para compilar los `.step` y `.stl` de todas las combinaciones y adjuntarlos en la pestaña **Releases**.

## 4. BOM y Camillas de Impresión (`.3mf`)

### Bill of Materials (BOM)

* [ ] Mantener una fuente única en `manufacturing/bom.csv` (o `.yaml`) y generar `manufacturing/BOM.md` con un script en Python.
* [ ] Incluir columnas: *Componente, Categoría, Cantidad, Especificación/Variante, Link de referencia, Notas*.
* [ ] Añadir sección de **herramientas necesarias** (cautín para insertos, llaves Allen, destornillador) y **peso estimado de filamento**.

### Camillas listas para imprimir (`PRINTING.md`)

* [ ] Preparar placas pre-orientadas en **OrcaSlicer** o **Bambu Studio** y exportarlas como `.3mf`:
  * `manufacturing/plates_3mf/plate_01_structural_petg.3mf` (piezas con carga/torque).
  * `manufacturing/plates_3mf/plate_02_shell_pla.3mf` (carcasas/estética).
* [ ] Documentar en `manufacturing/PRINTING.md`:
  * Captura cenital de cada camilla mostrando la orientación óptima.
  * Tabla con material, altura de capa, perímetros (*walls*), relleno (*infill %*) y tipo de soportes.
  * Notas clave de resistencia (capas perpendiculares al esfuerzo principal en brazos y *latches*; alojamientos de ejes paralelos a la cama).

## 5. Segunda Etapa: Manual de Ensamblaje Interactivo (Renders Limpios)

Inspirado en la claridad de [Specialist Docs](https://specialist-ai.github.io/specialist-docs/handheld/), pero con **identidad visual propia de GazeG1** y usando **renders PBR limpios** (sin necesidad de estilo *line art* ni Blender).

### Elementos clave por tarjeta de paso

* **Número de paso + botón Play (`▷`) o vista 3D:** muestra un render limpio de estudio por defecto y permite ver la animación corta de inserción o rotar el sub-ensamblaje.
* **Recuadro de tornillería (esquina superior derecha):** muestra el componente exacto con su cantidad y medida (ej. `2x M3`, `1x OV9732`).
* **Vista previa del sub-ensamblaje (esquina inferior derecha):** indica el resultado parcial del paso y si debe repetirse (`2x`).

### Pipeline automatizado en local (sin Blender)

* [ ] **Definir paleta de materiales de GazeG1:** colores diferenciados para piezas impresas en 3D, tornillería metálica, servos y electrónica al exportar desde `cq.Assembly()`.
* [ ] **Renders estáticos automáticos con F3D:** un script en Python (`scripts/render_steps.py`) recorre cada paso del ensamblaje, exporta el `.glb` y ejecuta `f3d` con la misma cámara y luz HDRI para generar todas las imágenes `.webp`/`.png` consistentes.
* [ ] **Alternativa interactiva en `/docs/assembly/`:** usar `<model-viewer>` o Three.js con los `.glb` por paso para que el usuario pueda rotar cada paso directamente en el navegador, o incrustar clips cortos grabados con PyVista/Three.js.
* [ ] **Publicar en GitHub Pages (`/docs/assembly/`)** y enlazarlo desde `README.md` y `ASSEMBLY.md`.

## 6. Estructura Sugerida del Repositorio

```text
GazeG1/
├── PLAN.md                   # Este archivo (estado y checklist vivo)
├── README.md                 # Demo, renders F3D, botón a visor 3D, guía rápida
├── docs/                     # GitHub Pages
│   ├── index.html            # Portada interactiva (<model-viewer> + .glb)
│   └── assembly/             # (Etapa 2) Manual paso a paso con renders/visor
├── hardware/
│   └── head/
│       ├── ASSEMBLY.md       # Guía paso a paso + video de montaje (Etapa 1)
│       ├── ov9732/           # .step, .stl y .glb actualizados con rear latch
│       └── zed-mini/
├── cad/
│   ├── source_step/          # Archivos .step base para trabajar en local
│   ├── configs/              # YAMLs por robot y por servo
│   └── build.py              # Script CadQuery para generar variantes y ensamblajes
├── scripts/
│   ├── render_steps.py       # Automatización de renders con F3D
│   └── generate_bom.py       # Genera BOM.md desde bom.csv
├── manufacturing/
│   ├── plates_3mf/           # Camillas listas para imprimir
│   ├── PRINTING.md           # Parámetros y capturas de orientación
│   ├── bom.csv               # Fuente de datos del BOM
│   └── BOM.md                # Tabla generada automáticamente
└── assets/                   # Renders F3D, videos y capturas de camillas
```