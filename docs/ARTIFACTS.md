# Artifact checklist

The files below are planned outputs, not evidence of completed work. Add each one only after creating it from the named source.

| Artifact | Source | Destination |
| --- | --- | --- |
| Schematic screenshot or SVG/PDF | KiCad schematic editor / `kicad-cli` | `docs/images/` or `hardware/exports/` |
| PCB top/bottom image | KiCad PCB editor / `kicad-cli` | `docs/images/` |
| 3D board render | KiCad 3D viewer | `docs/images/` |
| Enclosure render | Blender scene | `docs/images/` |
| Assembly render | Blender scene containing the final board dimensions | `docs/images/` |
| BOM CSV | KiCad BOM export plus manually verified supplier fields | `bom/` |
| Gerber archive and drill files | Validated KiCad PCB | `hardware/exports/gerbers/` |

The mechanical-layout render is generated from the KiCad board source. The case and wiring drawings are technical design drawings, not photographs or claims of a physical prototype. None of these artifacts indicate a fabrication-ready routed PCB.

Current completed artifact:

| Artifact | Source | Scope |
| --- | --- | --- |
| `macropad-mechanical-layout-3d.png` | `kicad-cli pcb render` | 3D view of the mechanical-layout study; no electrical components, nets, or routing. |
| `macropad-mechanical-layout-top.png` | `kicad-cli pcb render` | Straight-on KiCad mechanical-layout render. |
| `macropad-mechanical-layout-angle.png` | `kicad-cli pcb render` | Alternate KiCad mechanical-layout render. |
| `macropad-mechanical-layout.svg` | `kicad-cli pcb export svg` | Top mechanical placement drawing. |
| `macropad-case-top.svg` | Dimensioned technical drawing | Top-case opening and external-dimension plan. |
| `macropad-wiring-architecture.svg` | Electrical architecture drawing | Planned I²C, expander, matrix, and encoder allocation; not the final schematic. |
