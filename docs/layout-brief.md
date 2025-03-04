# Layout brief

## Confirmed direction

- Same overall control arrangement as the `unikie` reference project.
- Eight switch positions: three removed from the reference's eleven.
- Five EC11 rotary encoders.
- One Adafruit #938 1.3-inch monochrome 128×64 OLED breakout, mounted on the top face.
- Seeed Studio XIAO RP2040 and MCP23017-SP retained.
- Rectangular PCB and rectangular enclosure.

## Landscape layout selected

The mechanical placement is a **180 × 80 mm landscape rectangle**. The large footprint gives the display a clear central-right position while keeping five encoders in one top control row and the eight keys in a compact lower 4×2 grid.

| Element | Coordinates / placement | Notes |
| --- | --- | --- |
| PCB outline | 180 × 80 mm | All dimensions are a deliberate design target, not a measured physical board. |
| Display | Center `(105, 17)` | Adafruit #938 uses a 30.5 × 28 mm mounting-hole pattern. |
| Encoders E1–E5 | `(15,17)`, `(42,17)`, `(69,17)`, `(138,17)`, `(165,17)` | Five EC11s; display occupies the visual gap between E3 and E4. |
| Keys K1–K8 | x = `55, 80, 105, 130`; y = `47, 68` | Four columns × two rows. |
| Mounting holes H1–H4 | `(5,5)`, `(175,5)`, `(5,75)`, `(175,75)` | 3.2 mm clearance holes; confirm fastener choice before fabrication. |
| USB opening | Right edge, centered at y = `67` | XIAO is planned underside/right-facing; cutout must be checked against the actual module. |

## Electrical allocation selected

The XIAO RP2040 supplies 3.3 V and I²C to the MCP23017 and display. The MCP23017 is planned at address `0x20` (A0–A2 tied low); the display is `0x3C` by default. The two devices share SDA/SCL.

| MCP23017 pins | Function |
| --- | --- |
| GPA0–GPA3 | Four key-matrix row lines |
| GPA4–GPA5 | Two key-matrix column lines |
| GPA6–GPA7, GPB0–GPB7 | Five encoder A/B pairs (10 lines) |

This allocation consumes all 16 GPIOs. It uses only the A/B rotation contacts on each EC11; encoder push switches are intentionally not part of this revision.

## Mechanical handoff

Before fabrication, the hardware work must verify and record:

1. Board width × height and corner radius.
2. Origin and coordinates for each mounting hole.
3. XIAO USB connector face and enclosure opening dimensions.
4. Encoder center coordinates and shaft clearance.
5. Display module boundary, standoff height, and visible-window boundary.
6. Switch center coordinates and keycap clearance.
