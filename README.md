# Gopal's Macropad

A wide desktop macropad for shortcuts, media controls, and repeated actions. It combines five rotary encoders, eight MX switches, and a larger 1.3-inch OLED in a compact landscape form.

## The layout

The first pass is a **180 × 80 mm** rectangular board: a top row of five EC11 encoders around the OLED, with an eight-key 4 × 2 grid below. The PCB placement below is an actual KiCad render from the editable board file.

[![KiCad mechanical layout](docs/images/macropad-mechanical-layout-3d.png)](docs/images/macropad-mechanical-layout-3d.png)

![Top KiCad layout render](docs/images/macropad-mechanical-layout-top.png)

![Angled KiCad layout render](docs/images/macropad-mechanical-layout-angle.png)

![Top mechanical placement](docs/images/macropad-mechanical-layout.svg)

## Case direction

The case follows the same landscape rectangle. The top plate has eight key openings, five encoder openings, a recessed screen window, and a right-edge USB opening. This is a dimensioned case drawing, ready to be converted into the enclosure model once the actual components are fitted.

![Case top drawing](docs/images/macropad-case-top.svg)

## Electronics plan

The XIAO RP2040 shares I²C with the MCP23017 expander and the OLED. The expander supplies the 16 control lines needed for the 4 × 2 switch matrix and the five quadrature encoders. This is the current wiring architecture; the full KiCad schematic and routed PCB are the next revision.

![Wiring architecture](docs/images/macropad-wiring-architecture.svg)

## Parts

| Part | Quantity |
| --- | ---: |
| Seeed Studio XIAO RP2040 | 1 |
| MCP23017-SP I²C GPIO expander | 1 |
| Adafruit #938 1.3-inch OLED | 1 |
| EC11 rotary encoders | 5 |
| MX-compatible switches | 8 |
| DO-35 / SOD-27 diodes | 8 |

The complete sourcing and design-status notes are in [the BOM](bom/BOM.md).

## Current state

The mechanical layout, board render, case drawing, control allocation, and BOM are complete. The board is not fabrication-ready yet: the next revision adds the verified schematic, exact footprints, routing, ERC/DRC, and manufacturing files.

## License

MIT — see [LICENSE](LICENSE).
