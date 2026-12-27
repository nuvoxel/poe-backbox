#!/usr/bin/env python3
"""Post-process kicad-cli BOM/CPL exports into JLC-ready files.

BOM: one line per LCSC part. kicad-cli groups by Value, and our schematic
carries descriptive Values ("100n VDD", "5.1k AD0", "SS34 PoE-OR"), so the
same LCSC part fragments across many lines -- which JLC zeroes and
deselects by default. Merge on LCSC instead and keep the shortest Value as
the Comment. A single LCSC appearing on two different footprints is a real
design error (it means one of them has the wrong land), so that is fatal.

CPL: drop test points / mounting holes. They have no BOM line, so JLC sees
placements it cannot source and raises an engineering question.
"""
import csv, re, sys
from collections import defaultdict

def natkey(ref):
    m = re.match(r'([A-Za-z]+)(\d+)', ref)
    return (m.group(1), int(m.group(2))) if m else (ref, 0)

def bom(src, dst):
    rows = list(csv.reader(open(src, newline='')))
    head = [c.strip().lower() for c in rows[0]]
    ri, vi, fi, li = (head.index(k) for k in ('reference', 'value', 'footprint', 'lcsc'))
    g = defaultdict(list)
    for r in rows[1:]:
        if len(r) <= li or not r[li].strip():
            continue                       # no LCSC = not fitted by JLC
        g[r[li].strip()].append(r)
    out = []
    for lcsc, items in g.items():
        fps = {i[fi] for i in items}
        if len(fps) > 1:
            sys.exit(f"FATAL: {lcsc} used on {len(fps)} footprints: {sorted(fps)}")
        refs = sorted({i[ri].strip() for i in items}, key=natkey)
        comment = min((i[vi].strip() for i in items), key=lambda s: (len(s), s))
        out.append([comment, ','.join(refs), items[0][fi], lcsc])
    out.sort(key=lambda r: natkey(r[1].split(',')[0]))
    w = csv.writer(open(dst, 'w', newline=''))
    w.writerow(['Comment', 'Designator', 'Footprint', 'LCSC'])
    w.writerows(out)
    n = sum(len(r[1].split(',')) for r in out)
    print(f"BOM: {len(out)} lines (one per LCSC), {n} designators")
    return {d for r in out for d in r[1].split(',')}

SKIP = re.compile(r'^(TP|H|FID|LOGO)\d')

# JLC parses the CPL by COLUMN NAME and rejects the file outright if it cannot
# find them. kicad-cli's own header is not that format and has been renamed
# between KiCad versions (10 emits Ref/PosX/PosY/Rot/Side; earlier emitted
# Designator/Mid X/Mid Y/Rotation/Layer), so map by alias rather than trusting
# either spelling. JLC also wants the Layer capitalised and units on the
# coordinates -- bare numbers and lowercase 'bottom' are what failed.
ALIASES = {
    'Designator': ('designator', 'ref', 'reference', 'refdes'),
    'Val':        ('val', 'value', 'comment'),
    'Package':    ('package', 'footprint', 'pattern'),
    'Mid X':      ('mid x', 'posx', 'x', 'ref x'),
    'Mid Y':      ('mid y', 'posy', 'y', 'ref y'),
    'Rotation':   ('rotation', 'rot'),
    'Layer':      ('layer', 'side'),
}
JLC_COLS = ('Designator', 'Val', 'Package', 'Mid X', 'Mid Y', 'Rotation', 'Layer')

# Rotation corrections for JLC, BOTTOM side only.
#
# Taken from the rev-C order (SMT026081763655, 2026-08): its Part Placement
# page shows the placement as uploaded next to the one JLC's engineers
# corrected. Comparing the two, part by part:
#   - halo LEDs at 0 and 180 were turned 180; those at +90 and -90 were not
#   - U1 (LQFP-48, uploaded at 90) was turned to 0
#   - D1, U2, U3, D24 (all at 0), J6 (180), Y1 (90), M1 (-90) were left alone
# One rule fits all of it: JLC wants a bottom-side angle of (offset - kicad),
# with the offset depending on the footprint. An angle goes anticlockwise in
# JLC's bottom view.
#
# Footprints not listed get 0. Keep "Confirm Parts Placement" on when
# ordering; this only makes the preview start out closer.
BOTTOM_OFFSET = (
    (re.compile(r'^LED-SMD_4P-L4\.0-W1\.6-L$'), 180),   # SK6812SIDE halo LEDs
    (re.compile(r'^CRYSTAL-SMD_4P-L3\.2-W2\.5'), 180),  # Y1
    (re.compile(r'^Ag9900M$'), 180),                     # M1
    (re.compile(r'^LQFP-48_'), 90),                      # U1
    (re.compile(r'^SOT-23-6$'), 180),                    # rev-C D25; not on rev E
)

# Top side: only what JLC's preview of the rev-E upload showed (2026-12-27).
# The 2x20 header came out a quarter turn off its pads; the bridge rectifiers
# sat correctly.
TOP_OFFSET = (
    (re.compile(r'^HDR-SMD_2x20_P2\.54_PH-00695$'), 90),  # J1
)

def jlc_rotation(package, rot, layer):
    k = float(rot) % 360
    if layer != 'Bottom':
        off = next((o for rx, o in TOP_OFFSET if rx.search(package)), 0)
        return (k + off) % 360
    off = next((o for rx, o in BOTTOM_OFFSET if rx.search(package)), 0)
    return (off - k) % 360

def cpl(src, dst, placed):
    rows = list(csv.reader(open(src, newline='')))
    head = [c.strip().lower() for c in rows[0]]
    idx = {}
    for out, names in ALIASES.items():
        for n in names:
            if n in head:
                idx[out] = head.index(n); break
        else:
            sys.exit(f"FATAL: CPL source has no column for {out!r}; header was {rows[0]}")
    keep = [r for r in rows[1:] if r and not SKIP.match(r[idx['Designator']].strip())]
    out = []
    for r in keep:
        rec = {c: r[idx[c]].strip() for c in JLC_COLS}
        for c in ('Mid X', 'Mid Y'):
            v = rec[c].rstrip('m').rstrip('m')          # tolerate an existing suffix
            rec[c] = f"{float(v):.4f}mm"
        rec['Layer'] = rec['Layer'].capitalize()        # bottom -> Bottom
        rec['Rotation'] = f"{jlc_rotation(rec['Package'], rec['Rotation'], rec['Layer']):.6f}"
        out.append([rec[c] for c in JLC_COLS])
    w = csv.writer(open(dst, 'w', newline=''))
    w.writerow(JLC_COLS); w.writerows(out)
    refs = {r[0] for r in out}
    layers = {r[6] for r in out}
    print(f"CPL: {len(out)} placements, layers={sorted(layers)}")
    if not layers <= {'Top', 'Bottom'}: sys.exit(f"FATAL: bad Layer values {layers}")
    if refs - placed: sys.exit(f"FATAL: in CPL but no BOM line: {sorted(refs - placed)}")
    if placed - refs: sys.exit(f"FATAL: in BOM but not placed: {sorted(placed - refs)}")
    print("BOM/CPL cross-check: OK")

if __name__ == '__main__':
    placed = bom(sys.argv[1], sys.argv[2])
    cpl(sys.argv[3], sys.argv[4], placed)
