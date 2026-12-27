# Contributing

This board is shared by the in-wall keypad, the NuVoxel Panel and the NuVoxel
Shelf, so a change here lands in three products. Thanks for helping get it right.

Everyone taking part is expected to follow the
[code of conduct](CODE_OF_CONDUCT.md).

## Where things go

- **Something is wrong with the board** — open an
  [issue](https://github.com/nuvoxel/poe-backbox/issues). Say which revision you
  have (it is on the silkscreen), what you measured and with what, and include a
  photo if the problem is physical. Check
  [docs/KNOWN-ISSUES.md](docs/KNOWN-ISSUES.md) first.
- **A safety problem** — see [SECURITY.md](SECURITY.md).
- **Firmware** — that lives with the products, not here: start at
  [MMKeypad](https://github.com/nuvoxel/MMKeypad).

## Changing the design

- The project is KiCad 10. Files saved by an older version cannot be merged.
- Change the schematic and the board together, and run ERC and DRC before you
  open a pull request. Say in the pull request that both are clean, or list what
  is left and why.
- **Do not move the things other parts depend on** without saying so loudly:
  the board outline, the four M2.5 holes (92.0 × 50.0 mm), the 2×20 connector
  (J1), and the position of the halo LEDs. Enclosures and light guides in other
  repositories are cut to them.
- Keep the LCSC part number on every fitted part. `tools/mkfab.py` builds the
  BOM from it.
- Regenerate `fab/`, the renders and `cad/` with `./gen-fab.sh` in the same
  pull request, so the outputs match the design files.
- Say what was built. "Checked in KiCad" and "fabricated and measured" are both
  useful, and they are different.

## What must not be committed

- Vendor 3D models (`jlclib.3dshapes/`) and datasheets. Link to them.
- KiCad local state: backups, lock files, `.kicad_prl`. The `.gitignore` covers
  these.

Contributions are accepted under the project's license, Apache 2.0 (§5).
