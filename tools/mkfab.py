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
