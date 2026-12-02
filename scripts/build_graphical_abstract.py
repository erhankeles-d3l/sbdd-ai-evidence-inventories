#!/usr/bin/env python3
"""Graphical abstract for 'From Static Folds to Validated Ensembles' -- Inkscape-friendly SVG.

Writes graphical_abstract.svg and graphical_abstract.boxes.json next to this script.

Page: 130 x 62.65 mm (viewBox 1328 x 640 user units, 1 unit = 0.0979 mm = 0.2775 pt).
Built for editing in Inkscape 1.x:
  * Real Inkscape layers (Background, Header, Cards, Connectors, Evidence); every object sits in a
    labelled group with a stable id (Object > Objects... or the XML editor, Ctrl+Shift+X).
  * All text is live <text> in one family, DejaVu Sans (installed with most Linux desktops; for
    submission Elsevier prefers Arial or Helvetica, so Text > Select All, then change the font
    family once). Nothing is converted to outlines.
  * No markers, filters, gradients, clip paths, CSS classes or transforms. Arrowheads are plain
    filled paths, so they select and recolour like any other shape.
  * Protein outlines are closed cubic Bezier paths with 28 nodes each (edit with the node tool).
  * No non-standard attributes: the label-fit check reads graphical_abstract.boxes.json instead.

Content sources
  * Four objects and their experimental checks: Figure 1 (navy checks), Table 4 and Figure 3.
  * Evidence waffle, one square per method family: the 'All five' row of Table 7. Of 44 families the
    strongest evidence cited is retrospective computation for 32 (C0 26 + C1 6), prospective
    computation for 1 (C2), a measured compound for 7 (C3), cellular or animal activity for 2 (C4),
    a human outcome for none (C5); 2 not reported.
  * Population bars in the third card are schematic (0.70 / 0.20 / 0.10, as in Figure 2).

Colour logic follows Figure 1: slate = step on the chain, purple = weighted or kinetic object,
dashed purple = object no inventoried method delivers, gold = computational evidence,
navy = experimental evidence.

No third-party dependencies. See README.md for the Chrome commands that render PNG and PDF.
"""
import json
import math
import os

W, H = 1328.0, 640.0
MM_W, MM_H = 130.0, 130.0 * H / W

SLATE, SLATE_M, SLATE_L = '#40505e', '#7d8b97', '#aab4bd'
PURPLE = '#6c3fa0'
NAVY, NAVY_L = '#1f4e79', '#5b84b1'
GOLD, GOLD_D = '#c9972c', '#8a6208'
GREY, RED, LIG = '#c9ced3', '#b03a2e', '#e0762b'
INK, MUTE, WHITE = '#2b2f33', '#5f676e', '#ffffff'
FONT = "'DejaVu Sans'"

out, boxes = [], {}
ind = 1


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def emit(s):
    out.append('  ' * ind + s)


def open_g(gid, label, layer=False):
    global ind
    emit('<g id="%s" inkscape:label="%s"%s>' % (gid, esc(label), ' inkscape:groupmode="layer"' if layer else ''))
    ind += 1


def close_g():
    global ind
    ind -= 1
    emit('</g>')


def style(fill='none', stroke=None, sw=None, dash=None, opacity=None, round_=False):
    s = ['fill:' + fill]
    if stroke:
        s.append('stroke:' + stroke)
        s.append('stroke-width:%g' % sw)
        if round_:
            s.append('stroke-linejoin:round;stroke-linecap:round')
        if dash:
            s.append('stroke-dasharray:' + dash)
    else:
        s.append('stroke:none')
    if opacity is not None:
        s.append('opacity:%g' % opacity)
    return ';'.join(s)


def rect(gid, label, x, y, w, h, rx=0, **kw):
    emit('<rect id="%s" inkscape:label="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%g" ry="%g" style="%s"/>'
         % (gid, esc(label), x, y, w, h, rx, rx, style(**kw)))


def path(gid, label, d, **kw):
    emit('<path id="%s" inkscape:label="%s" d="%s" style="%s"/>' % (gid, esc(label), d, style(**kw)))


def text(gid, x, y, s, size=22, fill=INK, weight='normal', anchor='middle', box=None, sub=None):
    align = {'start': 'start', 'middle': 'center', 'end': 'end'}[anchor]
    st = ("font-size:%gpx;font-family:%s;font-weight:%s;fill:%s;text-anchor:%s;text-align:%s;stroke:none"
          % (size, FONT, weight, fill, anchor, align))
    inner = esc(s)
    if sub:
        inner += '<tspan style="font-size:%gpx" dy="%g">%s</tspan>' % (round(size * 0.7), round(size * 0.26), esc(sub))
    emit('<text id="%s" xml:space="preserve" x="%.1f" y="%.1f" style="%s"><tspan id="%s-line" x="%.1f" y="%.1f">%s</tspan></text>'
         % (gid, x, y, st, gid, x, y, inner))
    if box:
        boxes[gid] = [round(box[0], 1), round(box[1], 1)]


# ------------------------------------------------------------------ shapes
POCKET_ANGLE = -math.pi / 4
SQUASH = 0.86
NODES = 28


def smooth_closed(pts):
    n = len(pts)
    d = 'M %.1f,%.1f' % pts[0]
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6.0, p1[1] + (p2[1] - p0[1]) / 6.0)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6.0, p2[1] - (p3[1] - p1[1]) / 6.0)
        d += ' C %.1f,%.1f %.1f,%.1f %.1f,%.1f' % (c1 + c2 + p2)
    return d + ' Z'


def protein_d(cx, cy, r, depth, seed=0.0, rot=0.0):
    pts = []
    for i in range(NODES):
        t = 2 * math.pi * i / NODES
        f = (1.0 + 0.055 * math.sin(3 * t + 0.7 + seed) + 0.040 * math.sin(5 * t + 2.1 + 1.3 * seed)
             + 0.025 * math.sin(8 * t + 0.4 + seed))
        dt = math.atan2(math.sin(t - POCKET_ANGLE), math.cos(t - POCKET_ANGLE))
        f -= depth * math.exp(-(dt / 0.34) ** 2)
        a = t + rot
        pts.append((cx + r * f * math.cos(a), cy + r * f * SQUASH * math.sin(a)))
    return smooth_closed(pts)


def protein(gid, label, cx, cy, r, depth, fill, stroke, sw, seed=0.0, rot=0.0):
    path(gid, label, protein_d(cx, cy, r, depth, seed, rot), fill=fill, stroke=stroke, sw=sw, round_=True)


def ligand(gid, cx, cy, s, rot):
    open_g(gid, 'Ligand')
    hexp = [(cx + s * math.cos(rot + math.pi / 6 + k * math.pi / 3), cy + s * math.sin(rot + math.pi / 6 + k * math.pi / 3))
            for k in range(6)]
    ax, ay = cx + 1.9 * s * math.cos(rot + math.pi), cy + 1.9 * s * math.sin(rot + math.pi)
    bx, by = cx + s * math.cos(rot + math.pi), cy + s * math.sin(rot + math.pi)
    path(gid + '-stalk', 'Substituent bond', 'M %.1f,%.1f L %.1f,%.1f' % (bx, by, ax, ay),
         stroke=LIG, sw=round(0.34 * s, 1), round_=True)
    path(gid + '-ring', 'Ring', 'M ' + ' L '.join('%.1f,%.1f' % p for p in hexp) + ' Z',
         fill=LIG, stroke=WHITE, sw=1.6, round_=True)
    emit('<circle id="%s-tip" inkscape:label="Substituent" cx="%.1f" cy="%.1f" r="%.1f" style="%s"/>'
         % (gid, ax, ay, 0.42 * s, style(fill=LIG, stroke=WHITE, sw=1.4)))
    close_g()


def ligand_in_pocket(gid, cx, cy, r, depth, scale=0.17):
    rr = r * (1.0 - 0.72 * depth)
    ligand(gid, cx + rr * math.cos(POCKET_ANGLE), cy + rr * SQUASH * math.sin(POCKET_ANGLE), r * scale,
           POCKET_ANGLE + math.pi)


def flask(gid, x, y, s):
    open_g(gid, 'Flask icon')
    d = ('M %.1f,%.1f h %.1f M %.1f,%.1f v %.1f L %.1f,%.1f Q %.1f,%.1f %.1f,%.1f H %.1f Q %.1f,%.1f %.1f,%.1f '
         'L %.1f,%.1f V %.1f'
         % (x + .38 * s, y, .44 * s, x + .46 * s, y, .50 * s, x + .02 * s, y + 1.40 * s, x, y + 1.58 * s,
            x + .20 * s, y + 1.58 * s, x + 1.00 * s, x + 1.20 * s, y + 1.58 * s, x + 1.18 * s, y + 1.40 * s,
            x + .74 * s, y + .50 * s, y))
    path(gid + '-glass', 'Glass', d, stroke=WHITE, sw=2.4, round_=True)
    path(gid + '-liquid', 'Liquid',
         'M %.1f,%.1f H %.1f L %.1f,%.1f Q %.1f,%.1f %.1f,%.1f H %.1f Q %.1f,%.1f %.1f,%.1f Z'
         % (x + .22 * s, y + 1.02 * s, x + .98 * s, x + 1.15 * s, y + 1.40 * s, x + 1.17 * s, y + 1.52 * s,
            x + 1.00 * s, y + 1.52 * s, x + .20 * s, x + .04 * s, y + 1.52 * s, x + .05 * s, y + 1.40 * s),
         fill=WHITE, opacity=0.55)
    close_g()


def arrow_curve(gid, label, p0, c, p2, color, sw=3.0, head=15.0):
    """Quadratic curve with a filled-triangle head at p2 (no marker)."""
    ux, uy = p2[0] - c[0], p2[1] - c[1]
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    base = (p2[0] - ux * head, p2[1] - uy * head)
    end = (p2[0] - ux * head * 0.8, p2[1] - uy * head * 0.8)
    open_g(gid, label)
    path(gid + '-line', 'Curve', 'M %.1f,%.1f Q %.1f,%.1f %.1f,%.1f' % (p0 + c + end), stroke=color, sw=sw, round_=True)
    wing = head * 0.42
    path(gid + '-head', 'Arrowhead',
         'M %.1f,%.1f L %.1f,%.1f L %.1f,%.1f Z' % (p2[0], p2[1], base[0] - uy * wing, base[1] + ux * wing,
                                                    base[0] + uy * wing, base[1] - ux * wing),
         fill=color)
    close_g()


# =================================================================== document
M, GAP = 26.0, 26.0
CW = (W - 2 * M - 3 * GAP) / 4.0
CY0, CH = 76.0, 340.0
PIC = CY0 + 148.0

CARDS = [
    ('Predicted model', 'one static hypothesis', 'X-ray · cryo-EM · NMR', SLATE, False),
    ('Conformer set', 'alternatives, no weights', 'multi-conformer X-ray', SLATE, False),
    ('Equilibrium ensemble', '+ populations', 'NMR · DEER · SAXS', PURPLE, False),
    ('Kinetic model', '+ rates', 'NMR dispersion · SPR', PURPLE, True),
]
NAME_SIZE = {'Equilibrium ensemble': 22}

out.append('<?xml version="1.0" encoding="UTF-8" standalone="no"?>')
out.append('<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
           'xmlns:sodipodi="http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd" version="1.1" id="graphical-abstract" '
           'width="%.0fmm" height="%.2fmm" viewBox="0 0 %.0f %.0f">' % (MM_W, MM_H, W, H))
emit('<title>Graphical abstract: From static folds to validated ensembles</title>')
emit('<desc>Editable source. Layers: Background, Header, Cards (four groups), Connectors, Evidence. '
     'Text is live DejaVu Sans. Generated by build_graphical_abstract.py.</desc>')
emit('<sodipodi:namedview id="namedview" pagecolor="#ffffff" bordercolor="#666666" borderopacity="1" '
     'inkscape:pageopacity="1" inkscape:showpageshadow="false" inkscape:document-units="mm" '
     'inkscape:zoom="0.7" inkscape:cx="664" inkscape:cy="320" inkscape:current-layer="layer-cards"/>')

open_g('layer-background', 'Background', layer=True)
rect('page-background', 'White page', 0, 0, W, H, fill=WHITE)
close_g()

open_g('layer-header', 'Header', layer=True)
text('header-thesis', W / 2, 44, 'A model is not an ensemble; an ensemble is not a kinetic model', 30, INK, 'bold')
close_g()

open_g('layer-cards', 'Cards', layer=True)
for i, (name, adds, check, col, hollow) in enumerate(CARDS):
    k = i + 1
    x = M + i * (CW + GAP)
    cx = x + CW / 2
    open_g('card%d' % k, 'Card %d: %s' % (k, name))
    rect('card%d-frame' % k, 'Frame', x, CY0, CW, CH, rx=14,
         fill=WHITE if hollow else ('#f5f6f7' if col == SLATE else '#f8f5fb'), stroke=col, sw=2.6,
         dash='10,6' if hollow else None)
    text('card%d-name' % k, cx, CY0 + 46, name, NAME_SIZE.get(name, 27), INK if col == SLATE else PURPLE, 'bold',
         box=(x, x + CW))

    open_g('card%d-picture' % k, 'Pictogram')
    if k == 1:
        protein('card1-protein', 'Protein with pocket', cx, PIC, 72, 0.40, SLATE, SLATE, 3, seed=0.0)
        ligand_in_pocket('card1-ligand', cx, PIC, 72, 0.40)
    elif k == 2:
        for j, (dep, sd, rt, shade) in enumerate(((0.44, 0.0, 0.00, SLATE_M), (0.24, 0.9, 0.07, SLATE_L),
                                                  (0.05, 1.8, -0.06, SLATE_M), (0.32, 2.6, 0.12, SLATE_L))):
            protein('card2-conformer%d' % (j + 1), 'Conformer %d (pocket opening %.2f)' % (j + 1, dep),
                    cx, PIC, 68, dep, 'none', shade, 2.6, seed=sd, rot=rt)
    elif k == 3:
        base = PIC + 66
        for j, (dx, frac, dep, sd) in enumerate(((-88, 0.70, 0.04, 0.0), (0, 0.20, 0.22, 1.1), (88, 0.10, 0.44, 2.0))):
            bh = 6.0 + frac * 62.0
            open_g('card3-state%d' % (j + 1), 'State %d (population %.2f, schematic)' % (j + 1, frac))
            rect('card3-bar%d' % (j + 1), 'Population bar', cx + dx - 25, base - bh, 50, bh, rx=3, fill=PURPLE,
                 opacity=0.88)
            pcy = base - bh - 42
            protein('card3-protein%d' % (j + 1), 'Protein state', cx + dx, pcy, 36, dep, WHITE, PURPLE, 2.6, seed=sd)
            if dep > 0.3:
                ligand_in_pocket('card3-ligand', cx + dx, pcy, 36, dep, scale=0.26)
            close_g()
        path('card3-baseline', 'Baseline', 'M %.1f,%.1f H %.1f' % (cx - 128, base, cx + 128), stroke=PURPLE, sw=2,
             opacity=0.6)
    else:
        py = PIC - 6
        lx, rx = cx - 66, cx + 66
        protein('card4-closed', 'Closed state', lx, py, 44, 0.04, WHITE, PURPLE, 2.8, seed=0.0)
        protein('card4-open', 'Open state', rx, py, 44, 0.44, WHITE, PURPLE, 2.8, seed=2.0)
        ligand_in_pocket('card4-ligand', rx, py, 44, 0.44, scale=0.24)
        arrow_curve('card4-arrow-forward', 'Arrow k1', (lx + 24, py - 40), (cx, py - 74), (rx - 30, py - 44), PURPLE)
        arrow_curve('card4-arrow-back', 'Arrow k-1', (rx - 24, py + 44), (cx, py + 76), (lx + 30, py + 48), PURPLE)
        text('card4-label-k1', cx, py - 74, 'k', 23, PURPLE, 'bold', sub='1')
        text('card4-label-km1', cx, py + 92, 'k', 23, PURPLE, 'bold', sub='−1')
    close_g()

    text('card%d-adds' % k, cx, CY0 + 270, adds, 23, MUTE, box=(x, x + CW))

    open_g('card%d-check' % k, 'Experimental check')
    cx0, cx1 = x + 12, x + CW - 12
    chip_y = CY0 + 286
    rect('card%d-chip' % k, 'Chip', cx0, chip_y, cx1 - cx0, 40, rx=9, fill=NAVY)
    flask('card%d-flask' % k, cx0 + 11, chip_y + 8, 15)
    tx0 = cx0 + 34
    text('card%d-check-text' % k, (tx0 + cx1) / 2, chip_y + 27, check, 18, WHITE, 'bold', box=(tx0 - 4, cx1))
    close_g()

    if hollow:
        open_g('card4-tab', 'Tab: not delivered')
        rect('card4-tab-pill', 'Pill', cx - 140, CY0 - 16, 280, 32, rx=16, fill=WHITE, stroke=PURPLE, sw=2.2)
        text('card4-tab-text', cx, CY0 + 7, 'no inventoried method', 19, PURPLE, 'bold', box=(cx - 140, cx + 140))
        close_g()
    close_g()
close_g()

open_g('layer-connectors', 'Connectors', layer=True)
for i in range(3):
    gx = M + i * (CW + GAP) + CW + GAP / 2
    path('chevron%d' % (i + 1), 'Chevron %d' % (i + 1),
         'M %.1f,%.1f L %.1f,%.1f L %.1f,%.1f' % (gx - 6, PIC - 15, gx + 6, PIC, gx - 6, PIC + 15),
         stroke=SLATE_M, sw=5, round_=True)
close_g()

# ------------------------------------------------------------------ evidence
open_g('layer-evidence', 'Evidence', layer=True)
EY = CY0 + CH + 50
text('evidence-title', M, EY, 'Strongest evidence cited for each of 44 method families', 24, INK, 'bold', 'start')
CATS = [(32, GOLD, 'retrospective computation', INK, 'retrospective'),
        (1, GOLD_D, 'prospective computation', INK, 'prospective'),
        (7, NAVY_L, 'measured compound', INK, 'measured'),
        (2, NAVY, 'cells or animal', INK, 'cells-animal'),
        (2, GREY, 'not reported', MUTE, 'not-reported')]
SQ, SG, CGAP, ROWS = 32.0, 6.0, 12.0, 2
wx0, wy0 = M, EY + 18
spans, xcur = [], wx0
open_g('waffle', 'Waffle: one square per method family')
for n, colr, lab, _, key in CATS:
    open_g('waffle-' + key, '%d %s' % (n, lab))
    ncols = math.ceil(n / ROWS)
    for q in range(n):
        ci, ri = divmod(q, ROWS)
        rect('waffle-%s-%02d' % (key, q + 1), 'Family', xcur + ci * (SQ + SG), wy0 + ri * (SQ + SG), SQ, SQ, rx=5,
             fill=colr)
    close_g()
    spans.append((xcur, xcur + ncols * (SQ + SG) - SG))
    xcur += ncols * (SQ + SG) - SG + CGAP
close_g()
WEND = xcur - CGAP

by = wy0 + ROWS * (SQ + SG) + 2
for gid, (x0, x1), lab, col in (('brace-computation', (spans[0][0], spans[1][1]), 'computation only: 33', GOLD_D),
                               ('brace-experiment', (spans[2][0], spans[3][1]), 'experiment: 9', NAVY)):
    open_g(gid, lab)
    path(gid + '-line', 'Brace', 'M %.1f,%.1f v 8 H %.1f v -8' % (x0, by, x1), stroke=col, sw=2.4, round_=True)
    text(gid + '-text', (x0 + x1) / 2, by + 34, lab, 22, col, 'bold')
    close_g()

open_g('legend', 'Legend')
LX, ly = WEND + 48, EY + 2
for n, colr, lab, lcol, key in CATS:
    open_g('legend-' + key, lab)
    rect('legend-%s-swatch' % key, 'Swatch', LX, ly - 20, 27, 25, rx=5, fill=colr)
    text('legend-%s-count' % key, LX + 13.5, ly - 1, str(n), 16, WHITE if colr != GREY else INK, 'bold')
    text('legend-%s-label' % key, LX + 38, ly, lab, 21, lcol, 'normal', 'start')
    close_g()
    ly += 29
open_g('legend-human', 'human outcome')
rect('legend-human-swatch', 'Swatch', LX + 1, ly - 19, 25, 23, rx=5, fill=WHITE, stroke=RED, sw=2.4, dash='5,4')
text('legend-human-count', LX + 13.5, ly - 1, '0', 16, RED, 'bold')
text('legend-human-label', LX + 38, ly, 'human outcome', 21, RED, 'bold', 'start')
close_g()
close_g()
close_g()
out.append('</svg>')

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, 'graphical_abstract.svg'), 'w') as fh:
    fh.write('\n'.join(out) + '\n')
with open(os.path.join(here, 'graphical_abstract.boxes.json'), 'w') as fh:
    json.dump({'canvas': [W, H], 'pad': 6, 'boxes': boxes}, fh, indent=1)
print(os.path.join(here, 'graphical_abstract.svg'))
