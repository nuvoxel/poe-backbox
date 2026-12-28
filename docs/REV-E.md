# Rev E: what changes and why

Rev E is the next revision to be fabricated. The boards in use are Rev C. This
page records the decisions for Rev E. The faults it fixes are described in
[KNOWN-ISSUES.md](KNOWN-ISSUES.md).

Status: **ready to order, not ordered yet.** The board is fully routed, the
design-rule check reports no errors and no warnings, and the board matches the
schematic. The files to send are in `fab/`. Go through
[Check when you order](#check-when-you-order) first.

![Rev E, angled design render](rev-e-angled.jpg)

## Mechanical

| Item | Rev C | Rev E |
|---|---|---|
| Outline | 102.5 × 64.0 mm | **102.5 × 60.0 mm**, the same as the Waveshare panel, on the same four holes |
| Assembly | One side | **Two sides** |
| 40-pin connector to the panel | Through-hole header pushed in from the back, hand-soldered on the panel side | **Surface-mount 2 × 20 header on the panel side**, 3 mm pin, 1.5 mm base (Liansheng PH-00695, LCSC C2685180) |
| Gap between the boards | 4.45 mm, set by the panel's standoffs | **5.6 to 6.0 mm**, set by a 1.5 mm spacer on each standoff. The panel's speaker stands 5.5 mm off the panel and has to fit under our board |
| Network jack | Right-angle, mid-board, release tab trapped against the board | **HanRun HR873168AE** (LCSC C19724783): right-angle, release tab away from the board, 10/100, PoE+. It brings out the raw PoE pairs, so two MB10F bridge rectifiers (LCSC C108823) sit between it and the PoE module, on the panel side |
| USB-C | Fitted, but no plug can seat | **Removed.** Power is PoE, or 5 V on J7 |
| J7 | 2 × 7 header near the 40-pin edge | **Same part, orientation and pinout, moved about 12 mm toward the middle**, so the J7 breakout sits behind the board instead of hanging below it |

Why the connector changed: the panel's socket is a low, closed-bottom
surface-mount part. Passing pins through our board into it made pin length and
solder fillet height critical, and Rev C's connection was intermittent. A
matching surface-mount header keeps pins and solder out of the gap, and spacers
set the height. With no header holes along that edge, the halo LEDs can sit over
the header on the back, which is what lets the outline shrink to the panel's.

The speaker sets the gap. It is 3.8 mm thick and sits on the parts beside the
panel's USB-C ports, so its top is about 5.5 mm above the panel (measured). The
header would seat fully at a 5.3 mm gap, which is 0.2 mm too little. With
1.5 mm spacers on standoffs of 4.10 to 4.45 mm the gap is 5.6 to 5.95 mm. The
header then stops 0.3 to 0.65 mm short of fully seated, leaving 2.35 to 2.7 mm
of each 3 mm pin in the socket. Whether that is enough contact has to be tried
on a real panel. A header with a 2 mm base and the same 3 mm pin would seat
fully at this gap, if one is in stock.

The header has two locating pegs, 1.8 mm across and about 1.85 mm long, between
the rows one pin in from each end. The board has a 1.8 mm unplated hole for each.
JLC's own footprint and 3D model for the part both show them; the first Rev E
layout used a generic header footprint and had no holes.

The header's outer row of leads ends level with the board edge, because the
panel's socket is 4 mm from its own edge. The outer pads stop 0.3 mm short of
the edge, so those leads get a heel fillet and no toe fillet.

### J7 and the breakout

On Rev C the J7 breakout (r1.0, 70 × 29.5 mm) plugs on with its body running past
the 40-pin edge. Rev E moves J7 about 12 mm toward the middle of the board, in
the same orientation, so the same breakout lies wholly behind the board. Each
pin keeps its signal, so the breakout works on both revisions.

The breakout rides about 11 mm above the back. The PoE module and the network
jack are taller than that, so they sit in a strip along the button edge, clear
of it.

### Keep clear on the back, for the light guide

A band 5 mm wide around the whole edge holds only the halo LEDs, so a light
guide can lie flat against the board there. The LEDs reach 3.7 mm in from the
edge. Nothing taller than a small passive sits in front of the network jack.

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
3. **PHY address strap.** PHY_AD3 gets its own 10 k to ground, and the yellow
   jack LED is rewired from that pin to ground, so the address no longer depends
   on the LED. PHY_AD0 already has its pull-up.
4. **Jack LED resistors** 1 k → 470 Ω.
5. **REGOUT decoupling.** 100 nF beside U1 pin 8.
   **3.3 V decoupling** too: C91 (100 nF) across U1 pins 14 and 17, and C92
   beside pin 36, each under 2 mm from its pin. The nearest was C4, 21 mm and
   14 mm away ([issue 4](https://github.com/nuvoxel/poe-backbox/issues/4)). To
   make room, R3 moved and the 50 MHz clock now runs between C91's pads.
6. **I2C pull-ups** on the main SDA and SCL.

Nothing else is added. A current monitor (INA219), a temperature and humidity
sensor (AHT20) and a pressure sensor (HP203B) were considered and left out, to
hold the cost. None of the Rev C faults needs them.

## Ordering

- Turn flying-probe testing of the assembled board back on.
- Keep "Confirm Parts Placement" on. The placement file now carries the
  rotation fixes JLC made on the Rev C order (halo LEDs on the long edges and
  the PHY), worked out from that order's before-and-after placement pictures.
  The PoE module and U3 have turned 90 degrees since Rev C, so theirs follow
  the same rule without having been seen. JLC's preview of this upload showed
  the header a quarter turn off its pads; that is corrected in the file too,
  but not re-checked in the preview.
- JLC's quote for 10 boards on 2026-12-27, black, assembled both sides, with
  flying-probe test: $41.90 boards + $287.59 assembly = $329.49 before
  shipping, duty and tax. All 25 part lines matched and were in stock. That
  quote is from before C91 and C92 were added, so upload the current files and
  get a new one.

## Checked against the datasheets

Read from each maker's datasheet on 2026-12-27 and compared with the netlist
and footprints.

| Part | What was checked | Result |
|---|---|---|
| HR873168AE jack | Pins 1, 2 are the transmit pair (cable pins 1, 2); pins 4, 5 the receive pair (cable pins 3, 6); pin 3 is both centre taps; pin 6 is not fitted | Matches. Plus and minus are the right way round on both pairs |
| HR873168AE jack | PoE: pins 7, 8 are the centre taps of the two data pairs, pins 9, 10 the spare pairs | Matches. Each pair of pins feeds its own rectifier |
| HR873168AE jack | LEDs: green is 11 (anode), 12; yellow is 13 (anode), 14 | Matches |
| HR873168AE jack | Hole positions and sizes in the recommended layout | JLC's footprint matches every dimension |
| MB10F rectifier | Pins 1, 2 AC, 3 plus, 4 minus, numbered anticlockwise | Matches the symbol and JLC's footprint |
| DP9900M-5V module | Pins 1, 2 output, 3 return, 5, 6 input plus, 7, 8 input minus. No rectifiers inside | Matches |
| IP101GA | Pin numbers for the MDI pairs, INTR, REGOUT, ISET, reset and the LED pins | Matches |
| IP101GA | INTR is open drain and needs a pull-up; tied low it puts the PHY in loopback | Confirms the Rev C fault and the fix |
| IP101GA | LED wiring for an address bit of 1 (LED to 3.3 V) and of 0 (LED to ground), each with 5.1 k | Matches. R3 changed from 10 k to 5.1 k to follow it. Address is 1 |
| 40-pin header, J7, Qwiic | Each pin's signal against the previous design files, by position | Unchanged |

The PoE module is an 802.3af part: 9 W at 70 °C and 6 W at 85 °C for the 5 V
version.

## 3D models

The vendor models are not in this repository (see NOTICE). Put them in
`jlclib.3dshapes/` beside the board file and the 3D view, renders and STEP
export pick them up. The header uses JLC's model of the low-profile part.

The jack, the halo LEDs and the header point at the vendor STEP files, with
the offsets written into the footprints. EasyEDA's STEP files are not in the
same position as its VRML files, so substituting one for the other puts the
jack on the wrong side of the board.

## Check when you order

- Before you pay: part rotations in JLC's placement preview, for the jack, the
  header and the bridge rectifiers.
- On the first board: that the header makes good contact at the spaced-out gap.
  Socket height and standoff height have not been measured on a panel yet.
- The renders in `docs/` were made before C91 and C92 were added and R3 moved.
