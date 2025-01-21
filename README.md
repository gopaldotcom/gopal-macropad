# Gopal's Macropad

A small desktop macropad being built as a hands-on hardware project. It takes inspiration from the friendly, visual Hackpad project style, but this will be its own design and board.

The project is intentionally starting with the hardware. Firmware will come later, after the schematic, PCB, enclosure, and parts list are settled.

## The idea

I want a compact pad that can live next to a keyboard for shortcuts and repeat actions. The exact switch layout, rotary controls, controller, display, and enclosure details are still being chosen, so this repository does not pretend those decisions have been made yet.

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

## Status

**Hardware planning.** No schematic, PCB, dimensions, electrical claims, or performance results have been added until they can be documented accurately.

## Credits

The repository organization and presentation goal were informed by the [unikie Hackpad](https://github.com/uniquepersun/hackpad/tree/main/hackpads/unikie/). This project will use an original circuit, layout, enclosure, documentation, and visuals.

## License

MIT — see [LICENSE](LICENSE).
