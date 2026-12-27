# Rev E: what changes and why

Rev E is the next revision to be fabricated. Rev D was never built; the boards
in use are Rev C. This page records the decisions for Rev E. The faults it
fixes are described in [KNOWN-ISSUES.md](KNOWN-ISSUES.md).

Status: **decisions made, design not started.** Nothing here has been drawn,
routed or built yet.

## Mechanical

| Item | Rev C / D | Rev E |
|---|---|---|
| Outline | 102.5 × 64.0 (C), 102.5 × 62.3 (D) | **102.5 × 60.0 mm**, the same as the Waveshare panel, on the same four holes |
| Assembly | One side | **Two sides** |
| 40-pin connector to the panel | Through-hole header pushed in from the back, hand-soldered on the panel side | **Surface-mount 2 × 20 header on the panel side**, 3 mm pin, 1.5 mm base (Liansheng PH-00695, LCSC C2685180) |
| Gap between the boards | 4.45 mm, set by the panel's standoffs | **About 5.3 mm**, set by the mated connector. A spacer of about 0.9 mm goes on each standoff |
| Network jack | Right-angle, mid-board, facing 30 mm of board | **Vertical PoE jack**, cable plugs in from behind (LINK-PP LPJD1155BDNL, LCSC C49274797) |
| USB-C | Fitted, but no plug can seat | **Removed.** Power is PoE, or 5 V on J7 |
| J7 | 2 × 7 header | **Unchanged**: same part, position and pinout |

Why the connector changed: the panel's socket is a low, closed-bottom
surface-mount part. Passing pins through our board into it made pin length and
solder fillet height critical, and Rev C's connection was intermittent. A
matching surface-mount header keeps pins and solder out of the gap, and spacers
set the height. With no header holes along that edge, the halo LEDs can sit over
the header on the back, which is what lets the outline shrink to the panel's.

The spacer height is from datasheet figures (3.8 mm socket, 1.5 mm header base)
and still needs checking with calipers on a real panel. Size it a few tenths
taller than the fully seated height, so the spacers carry the board.

### Keep clear on the panel side

Parts and through-hole pins on our panel-facing side must stay off:

- the ESP32-P4 shield can (about 22 × 18 mm, near the middle, 2.92 mm tall);
- the display and camera ribbon connectors and the three inductors;
- the ESP32-C6 module and its antenna, top right. No copper over the antenna;
- the left third next to the two USB-C ports, where the panel's speaker sits.

Positions are in the panel model in
[MMKeypad](https://github.com/nuvoxel/MMKeypad) under `hardware/reference/`.

## Electrical

Must fix:

1. **PHY INTR pull-up.** 5.1 k from U1 pin 48 to +3V3_PHY. Without it the PHY
   starts in loopback and a managed switch can shut the port.
2. **Halo data pull-down.** 10 k on HALO_DIN_3V3 at U3, so the LEDs stay dark
   when no panel is fitted.
3. **PHY address straps.** PHY_AD0 and PHY_AD3 get their own 10 k to ground, so
   the address no longer depends on the jack LEDs.
4. **Jack LED resistors** 1 k → 470 Ω.
5. **REGOUT decoupling.** 100 nF beside U1 pin 8.
6. **I2C pull-ups** on the main SDA and SCL.

Added:

| Part | Does | Bus | Address |
|---|---|---|---|
| INA219 (LCSC C138706) | Voltage and current on the PoE 5 V rail, so firmware knows PoE is present and what the board draws | I2C | 0x40 |
| AHT20 (LCSC C2757850) | Temperature and humidity | I2C | 0x38 |
| HP203B (LCSC C138665) | Barometric pressure | I2C | 0x76 |

The sensors go on the panel side, away from the PoE module. Expect temperature
to read warm inside a wall box; firmware will need an offset. No J7 pin is used
for any of this.

## Ordering

- Turn flying-probe testing of the assembled board back on.
- The PoE module (LCSC C5380106) is single-source with low stock. Buy spares.
- The case, light guide and shelf mount change with the outline and the deeper
  stack.

## Still to measure or confirm

- Socket height and standoff height on one panel, for the spacer.
- The speaker's thickness. About 4.3 mm fits under the board at this gap.
- The vertical jack's body height and pin positions, from its drawing.
- The HP203B's address strap and its firmware driver.
