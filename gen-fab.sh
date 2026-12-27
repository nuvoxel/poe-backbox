#!/usr/bin/env bash
# Regenerate the JLC fab package. Run from this directory:  ./gen-fab.sh
#
# Board is 4-layer (rev-C/D/E; rev-E has parts on both sides): F.Cu / In1.Cu=GND / In2.Cu=PWR / B.Cu.
# Protel extensions are kept ON so the inner layers land as .g1/.g2 with
# Copper,L2,Inr / Copper,L3,Inr in the .gbrjob -- exporting with
# --no-protel-ext names them GND.gbr / PWR.gbr, which is not self-describing
# to a CAM operator.
set -euo pipefail
K="${KICAD_CLI:-/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli}"
P=backbox-poe
LAYERS="F.Cu,In1.Cu,In2.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts"

rm -rf fab/gerbers && mkdir -p fab/gerbers
"$K" pcb export gerbers --layers "$LAYERS" --subtract-soldermask -o fab/gerbers "$P.kicad_pcb"
"$K" pcb export drill --format excellon --drill-origin absolute --excellon-separate-th \
     --generate-map --map-format gerberx2 -o fab/gerbers "$P.kicad_pcb"
(cd fab/gerbers && rm -f "../$P-gerbers.zip" && zip -q "../$P-gerbers.zip" ./*)

# Ungrouped exports; tools/mkfab.py does the JLC-specific merging and filtering
# (one BOM line per LCSC, no test points in the CPL) and cross-checks the two.
"$K" sch export bom --fields "Reference,Value,Footprint,LCSC Part" \
     --labels "Reference,Value,Footprint,LCSC" --group-by "" \
     -o "fab/$P-BOM-raw.csv" "$P.kicad_sch"
"$K" pcb export pos --side both --format csv --units mm --use-drill-file-origin \
     --exclude-dnp -o "fab/$P-CPL-raw.csv" "$P.kicad_pcb"
python3 tools/mkfab.py "fab/$P-BOM-raw.csv" "fab/$P-BOM.csv" \
                       "fab/$P-CPL-raw.csv" "fab/$P-CPL.csv"
rm -f "fab/$P-BOM-raw.csv" "fab/$P-CPL-raw.csv"

# The schematic as a PDF, for anyone without KiCad.
"$K" sch export pdf -o docs/schematic.pdf "$P.kicad_sch"

"$K" pcb render --side top    --use-board-stackup-colors --background opaque --quality high -w 1600 -h 1000 -o docs/render-top.png   "$P.kicad_pcb"
"$K" pcb render --side bottom --use-board-stackup-colors --background opaque --quality high -w 1600 -h 1000 -o docs/render-bottom.png "$P.kicad_pcb"

# A schematic anyone can read without KiCad.
"$K" sch export pdf -o docs/schematic.pdf "$P.kicad_sch"

# Mechanical hand-off for case design. REV is baked into the filenames so a
# stale outline can't be mistaken for the current one -- the board went
# 60.7 -> 64.0mm tall in rev-C and back to 62.3mm in rev-D (south-edge trim
# for the case bore), and a wrong STEP would silently misfit.
REV=revE
mkdir -p cad
"$K" pcb export step --subst-models --no-dnp -o "cad/$P-$REV.step" "$P.kicad_pcb"
"$K" pcb export dxf --layers Edge.Cuts --output-units mm --mode-single \
     -o "cad/$P-$REV-edge.dxf" "$P.kicad_pcb"
echo "fab/ and cad/ regenerated"
