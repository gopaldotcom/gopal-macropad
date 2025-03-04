# Bill of Materials

This is the source-of-truth BOM while the macropad is being designed. Confirmed choices preserve the electronics used by the reference project; unknown supplier details remain **TBD** until the schematic and PCB are captured.

| Group | Part / specification | Qty. | Footprint / interface | Status | Notes |
| --- | --- | ---: | --- | --- | --- |
| Controller | Seeed Studio XIAO RP2040 | 1 | XIAO RP2040 module footprint | Chosen | Same controller choice as the reference. |
| Key switches | Cherry MX-compatible switches | 8 | TBD | Count chosen | Three of the reference's eleven switch positions are removed; exact unit sizes/locations still need marking. |
| Diodes | Through-hole DO-35 / SOD-27, 7.62 mm horizontal | 8 | DO-35, 7.62 mm horizontal | Count chosen | Same diode package choice; one diode per switch. |
| Rotary encoders | Alps EC11E, vertical, 20 mm, circular mounting holes | 5 | EC11 vertical | Chosen | Same encoder choice as the reference. |
| Display | Adafruit #938 1.3-inch monochrome 128×64 OLED breakout | 1 | 30.5 × 28 mm mounting-hole pattern; I²C | Chosen | Larger physical display. Its selectable `0x3C`/`0x3D` address does not conflict with the expander's planned `0x20`. |
| I/O expander | MCP23017-SP | 1 | DIP-28, 7.62 mm | Chosen | Same expander choice as the reference. |
| USB connector | Provided by the XIAO RP2040 module | 1 | Module-mounted | Chosen | Location drives the rectangular enclosure cutout. |
| Reset / boot control | Provided by the XIAO RP2040 module | 1 | Module-mounted | Chosen | Verify access through the enclosure before finalizing. |
| I²C connector | JST-SH 4-pin / Qwiic-compatible connector | 1 | 1.0 mm pitch, 4-pin | Planned | Connects the OLED breakout; exact board-side footprint must match the selected cable. |
| Decoupling capacitor | 100 nF ceramic | 1 | TBD | Planned | Place at the MCP23017 supply pins. |
| Reset pull-up | 10 kΩ resistor | 1 | TBD | Planned | Holds MCP23017 RESET high; final value/package require schematic review. |
| Mounting hardware | TBD | TBD | TBD | To decide | Derived from the PCB outline and enclosure strategy. |
| Case material | TBD | TBD | N/A | To decide | Select only after board dimensions are frozen. |

When KiCad sources exist, a generated BOM can be added alongside this file. It should not replace the supplier part numbers, sourcing links, or notes maintained here.
