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

The mechanical-layout render is generated from the KiCad board source. The committed Blender script will generate enclosure renders from the same coordinates when Blender's headless Metal backend is available. These artifacts show the selected design placement, not a photographed physical build or a fabrication-ready routed PCB.

Current completed artifact:

| Artifact | Source | Scope |
| --- | --- | --- |
| `macropad-mechanical-layout-3d.png` | `kicad-cli pcb render` | 3D view of the mechanical-layout study; no electrical components, nets, or routing. |
| `macropad-mechanical-layout.svg` | `kicad-cli pcb export svg` | Top mechanical placement drawing. |
