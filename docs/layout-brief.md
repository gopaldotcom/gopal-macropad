# Layout brief

## Confirmed direction

- Same overall control arrangement as the `unikie` reference project.
- Eight switch positions: three removed from the reference's eleven.
- Five EC11 rotary encoders.
- One display, larger than the reference 128×64 OLED.
- Seeed Studio XIAO RP2040 and MCP23017-SP retained.
- Rectangular PCB and rectangular enclosure.

## Still needed before a real KiCad design

The phrase “bigger display” is not enough to select a schematic symbol, footprint, board clearance, or case cutout. Record the exact display part number/link and its module dimensions first.

Also identify the three removed switch positions. That allows the matrix wiring, keycap sizing, board outline, mounting positions, and enclosure model to be tied to the actual layout rather than guessed.

## Mechanical handoff

When the display and board dimensions are known, the hardware work will record:

1. Board width × height and corner radius.
2. Origin and coordinates for each mounting hole.
3. XIAO USB connector face and enclosure opening dimensions.
4. Encoder center coordinates and shaft clearance.
5. Display module boundary, standoff height, and visible-window boundary.
6. Switch center coordinates and keycap clearance.
