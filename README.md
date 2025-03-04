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

## Hardware checklist

- [x] Confirm the controls and physical layout direction
- [x] Choose the controller and electrical interface direction
- [ ] Select the exact larger display module and footprint
- [ ] Set rectangular board dimensions and mounting-hole coordinates
- [ ] Capture the schematic in KiCad
- [ ] Lay out the PCB and record ERC/DRC results
- [ ] Export the BOM and manufacturing files
- [ ] Model the enclosure around the measured board geometry
- [ ] Add real KiCad and Blender screenshots

## Status

**Hardware planning.** No schematic, PCB, dimensions, electrical claims, or performance results have been added until they can be documented accurately.

## Credits

The repository organization and presentation goal were informed by the [unikie Hackpad](https://github.com/uniquepersun/hackpad/tree/main/hackpads/unikie/). This project will use an original circuit, layout, enclosure, documentation, and visuals.

## License

MIT — see [LICENSE](LICENSE).
