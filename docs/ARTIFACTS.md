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

The local machine used to initialize this repository did not have `kicad-cli` or Blender installed, so no fake exports or placeholder screenshots were created.
