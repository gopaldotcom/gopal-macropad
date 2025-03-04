# Gopal's Macropad

A small desktop macropad being built as a hands-on hardware project. It takes inspiration from the friendly, visual Hackpad project style, but this will be its own design and board.

The project is intentionally starting with the hardware. Firmware will come later, after the schematic, PCB, enclosure, and parts list are settled.

## The idea

I want a compact pad that can live next to a keyboard for shortcuts and repeat actions. The control arrangement follows the reference project, with three switch positions removed, and the enclosure/PCB will use a rectangular outline. It keeps the same controller, encoder, expander, switch, and diode choices as the reference. The display is intentionally larger, but its exact module has not been selected yet.

## What is here now

- project notes and a decision checklist
- a BOM template, so every purchased or specified part can be tracked
- reserved folders for KiCad sources, manufacturing files, enclosure files, and real exported screenshots
- a firmware placeholder only — no firmware code yet

## Planned repository layout

```text
hardware/kicad/       KiCad schematic and PCB source files
hardware/exports/     ERC/DRC reports, PDFs, SVGs, and board renders
bom/                  Human-maintained parts list and KiCad BOM exports
enclosure/blender/    Blender source, parametric case script, and STL/OBJ files
docs/images/          Screenshots exported from KiCad or Blender (never AI-generated)
firmware/             Reserved for the later firmware phase
```

## Build notes

The mechanical design will use the final PCB outline, mounting-hole coordinates, component heights, and connector position. That keeps the enclosure useful instead of being a nice-looking but unfittable model.

## Layout

The first layout pass is a landscape 180 × 80 mm rectangle: five encoders along the top, a physically larger 1.3-inch OLED, and eight keys in a 4 × 2 grid. It is a real KiCad mechanical-layout file and render, not a claim that the board is electrically routed or manufactured.

[![KiCad mechanical-layout render](docs/images/macropad-mechanical-layout-3d.png)](docs/images/macropad-mechanical-layout-3d.png)

The editable source is [hardware/kicad/gopal-macropad-mechanical-layout.kicad_pcb](hardware/kicad/gopal-macropad-mechanical-layout.kicad_pcb). Detailed coordinates and the planned GPIO allocation are in [docs/layout-brief.md](docs/layout-brief.md).

## Hardware checklist

- [x] Confirm the controls and physical layout direction
- [x] Choose the controller and electrical interface direction
- [x] Select the larger display module and mechanical envelope
- [x] Set landscape board dimensions and mounting-hole coordinates
- [x] Create and export the mechanical-layout study
- [ ] Capture the electrical schematic and verify the complete circuit
- [ ] Lay out the PCB and record ERC/DRC results
- [ ] Export the BOM and manufacturing files
- [ ] Model the enclosure around the measured board geometry
- [ ] Add real KiCad and Blender screenshots

## Status

**Mechanical layout complete; electrical design next.** The KiCad board file is not fabrication-ready: it intentionally has no netlist, electrical footprints, routed copper, or Gerber release.

## Credits

The repository organization and presentation goal were informed by the [unikie Hackpad](https://github.com/uniquepersun/hackpad/tree/main/hackpads/unikie/). This project will use an original circuit, layout, enclosure, documentation, and visuals.

## License

MIT — see [LICENSE](LICENSE).
