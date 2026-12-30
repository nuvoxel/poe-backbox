# NuVoxel PoE Backbox

A carrier board that adds PoE power, wired Ethernet and a 24-LED halo to the
[Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm).
It plugs onto the panel's 40-pin back header, so one network cable runs the
whole thing. Designed in KiCad 10.

![Rev E, component side (render)](docs/render-bottom.png)

> [!NOTE]
> The files here are **Rev E**, ready to send to a board maker. None has been
> ordered yet, so go through the
> [checks to make when you order](docs/REV-E.md#check-when-you-order), and test
> your first board with [docs/BRINGUP.md](docs/BRINGUP.md). The boards in use and
> in the shop's stock are Rev C, built and tested; what to know about them is in
> [docs/KNOWN-ISSUES.md](docs/KNOWN-ISSUES.md).

| Rev C, built | Rev C on the back of the panel, halo lit |
|---|---|
| ![A built Rev C board, component side](docs/rev-c-board.jpg) | ![A Rev C board plugged onto the panel, with its side lights on](docs/rev-c-on-panel.jpg) |

## Buy one built

If you would rather not have boards made, the NuVoxel shop sells this board
assembled and tested, and the display it plugs onto:

- [NuVoxel PoE Panel Board](https://shop.nuvoxel.com/products/nuvoxel-poe-panel-board)
- [Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://shop.nuvoxel.com/products/waveshare-esp32-p4-wifi6-touch-lcd-4-3)

## What is on it

| Block | Part |
|---|---|
| PoE | 802.3af powered device, DP9900M-5V isolated 5 V module (M1), two MB10F bridge rectifiers |
| Ethernet | 10/100, IP101GA PHY over RMII (U1), HR873168AE PoE network jack (J2) |
| Halo | 24 × SK6812SIDE-A side-emitting RGB LEDs around the edge, buffered by a 74AHCT1G125 |
| Expansion | Qwiic I²C (J6), 2×7 GPIO header (J7) |
| Panel connector | 2×20, 2.54 mm, surface-mount, on the panel side (J1) |

4 layers (signal / GND / +5 V / signal), 102.5 × 60.0 mm, parts on both
sides. Four M2.5 holes at 92.0 × 50.0 mm match the panel's standoffs.

## Status

| Revision | State |
|---|---|
| Rev C | Built and brought up in September 2026. PoE and Ethernet work together over one cable (100 Mbit/s full duplex) with the firmware fix described in the known issues. |
| **Rev E** | **These files.** Ready to order, not ordered yet. What changed is in [docs/REV-E.md](docs/REV-E.md). |

## Files

| Path | What it is |
|---|---|
| `backbox-poe.kicad_pro` / `.kicad_sch` / `.kicad_pcb` | The KiCad project |
| `jlclib.*`, `backbox-poe.kicad_sym` | Project symbols and footprints |
| `fab/` | Rev E gerbers, BOM and placement file, in JLCPCB's format |
| `cad/` | Board outline as DXF |
| `docs/schematic.pdf` | The schematic, for reading without KiCad |
| `docs/PINOUT.md` | J1, J6 and J7, pin by pin |
| `docs/REV-E.md` | Rev E: decisions, and checks to make when you order |
| `docs/KNOWN-ISSUES.md` | Faults found on Rev C, and what Rev E changes |
| `docs/BRINGUP.md` | How to test a new board safely |
| `docs/parts.csv` | The parts list by name and quantity, for people. `fab/backbox-poe-BOM.csv` is the one for JLCPCB |
| `gen-fab.sh` | Regenerates `fab/`, the renders and the CAD exports |

`gen-fab.sh` uses `kicad-cli` from the macOS KiCad app; set `KICAD_CLI` to use
another path. Vendor 3D models are not included (see [NOTICE](NOTICE)), so some
parts are missing from the 3D view and from regenerated renders and STEP files.

## Projects that use it

[MMKeypad](https://github.com/nuvoxel/MMKeypad), the wall-mount keypad, has
firmware for the panel and an in-wall enclosure for
[both Rev C and Rev E](https://github.com/nuvoxel/MMKeypad/tree/main/hardware). [NuVoxel Panel](https://github.com/nuvoxel/panel) uses
the same stack for workshop machines.

[NuVoxel Shelf](https://github.com/nuvoxel/panel/tree/main/hardware/shelf) uses it as the controller for
a smart filament rack. The J7 breakout, which takes in 5 V and has the sockets
for the rack's bays and lights, belongs to that project.

## Safety

The PoE side carries up to 57 V. Some of the RJ45's through-hole pins are at
that voltage and face the panel. Keep them clear of its metal shield can.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). To report a safety problem, see
[SECURITY.md](SECURITY.md). Everyone taking part follows the
[code of conduct](CODE_OF_CONDUCT.md).

## License

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
