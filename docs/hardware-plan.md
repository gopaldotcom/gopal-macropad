# Hardware plan

## Design direction

This will be an original compact macropad, not a reproduction of the reference project. The change from the reference is intentionally being decided before schematic work: the final control layout and interface set will be documented here once chosen.

## Decisions needed before KiCad

1. Switch count and physical arrangement.
2. Whether there are rotary encoders, a display, or both.
3. Controller board or bare MCU, and its USB connection.
4. Diode/package preference and the keyboard matrix row/column count.
5. Board outline, mounting-hole coordinates, USB side, and connector clearance.
6. Enclosure material, fastener style, and any required cutouts.

## Real screenshots policy

`docs/images/` will only contain exports or screenshots from KiCad and Blender:

- schematic PDF/SVG or KiCad screenshot
- 2D PCB view and 3D board render
- Blender enclosure render and assembled-fit render

No AI-generated images will be presented as a hardware render, and no image will imply a completed test or physical build that has not happened.

## Validation plan

Once source files exist, the repository will record KiCad ERC and DRC outputs. Gerbers, drill files, and the final BOM will be generated from the checked design and kept in the release/manufacturing area.
