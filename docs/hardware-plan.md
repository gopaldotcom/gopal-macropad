# Hardware plan

## Design direction

This will be an original compact macropad, not a reproduction of the reference project. It retains the reference project's controller, expander, five encoders, switch/diode families, and general control layout. The physical changes are an eight-switch version of that layout (three positions removed), a larger display, and a rectangular PCB/case.

## Decisions needed before KiCad

1. Which three switch positions are removed from the reference layout.
2. Exact larger display module, interface, voltage, physical outline, and viewing-window size.
3. Matrix row/column assignment for the eight remaining switches and how the five encoders connect through the MCP23017.
4. Rectangular PCB width/height, corner treatment, mounting-hole coordinates, USB side, and connector clearance.
5. Enclosure material, fastener style, and display/USB/encoder cutouts.

## Real screenshots policy

`docs/images/` will only contain exports or screenshots from KiCad and Blender:

- schematic PDF/SVG or KiCad screenshot
- 2D PCB view and 3D board render
- Blender enclosure render and assembled-fit render

No AI-generated images will be presented as a hardware render, and no image will imply a completed test or physical build that has not happened.

## Validation plan

Once source files exist, the repository will record KiCad ERC and DRC outputs. Gerbers, drill files, and the final BOM will be generated from the checked design and kept in the release/manufacturing area.
