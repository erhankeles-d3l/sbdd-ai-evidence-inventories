#!/usr/bin/env python3
"""Check graphical_abstract.svg for text that overruns its box or the canvas.

Inlines the SVG in a page, lets headless Chrome measure every <text> with the real font, and prints
any element whose bounding box leaves the canvas or, for ids listed in graphical_abstract.boxes.json,
its container (minus the json's pad). Also audits the SVG for Inkscape-hostile features.
Exit status 1 on any problem.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

here = os.path.dirname(os.path.abspath(__file__))
svg = open(os.path.join(here, 'graphical_abstract.svg')).read()
meta = json.load(open(os.path.join(here, 'graphical_abstract.boxes.json')))

problems = []
for pat, why in ((r'<marker', 'marker'), (r'<style', 'CSS block'), (r'class="', 'CSS class'), (r'transform=', 'transform'),
                 (r'<filter|<linearGradient|<radialGradient|<clipPath|<mask', 'filter/gradient/clip'),
                 (r'data-[a-z0-9-]+=', 'data- attribute'), (r'<image', 'embedded raster'), (r'<use', 'use/symbol')):
    if re.search(pat, svg):
        problems.append('contains ' + why)
ids = re.findall(r' id="([^"]+)"', svg)
if len(ids) != len(set(ids)):
    problems.append('duplicate ids: %s' % sorted({i for i in ids if ids.count(i) > 1})[:5])
for tid in meta['boxes']:
    if tid not in ids:
        problems.append('boxes.json id missing from svg: ' + tid)
print('layers: %d | groups: %d | text elements: %d | paths: %d | rects: %d'
      % (svg.count('inkscape:groupmode="layer"'), svg.count('<g '), svg.count('<text '), svg.count('<path '),
         svg.count('<rect ')))

page = """<!doctype html><html><head><meta charset="utf-8"></head><body>%s<pre id="out"></pre>
<script>
const META = %s;
const root = document.querySelector('svg');
const W = META.canvas[0], H = META.canvas[1], PAD = META.pad;
const rows = [];
for (const t of root.querySelectorAll('text')) {
  const b = t.getBBox();
  let x0 = 0, x1 = W;
  if (META.boxes[t.id]) { x0 = META.boxes[t.id][0] + PAD; x1 = META.boxes[t.id][1] - PAD; }
  const bad = b.x < x0 || b.x + b.width > x1 || b.y < 0 || b.y + b.height > H;
  rows.push((bad ? 'OVER ' : 'ok   ') + b.x.toFixed(1) + '..' + (b.x + b.width).toFixed(1) + ' in ' +
            x0.toFixed(1) + '..' + x1.toFixed(1) + '  ' + t.id + '  ' + t.textContent);
}
document.getElementById('out').textContent = rows.join('\\n');
</script></body></html>""" % (svg, json.dumps(meta))

with tempfile.TemporaryDirectory() as td:
    p = os.path.join(td, 'check.html')
    open(p, 'w').write(page)
    dom = subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox', '--dump-dom', 'file://' + p],
                         capture_output=True, text=True, timeout=120).stdout
m = re.search(r'<pre id="out">(.*?)</pre>', dom, re.S)
report = (m.group(1) if m else '').replace('&amp;', '&')
print(report)
if not m:
    problems.append('Chrome did not return a measurement')
if 'OVER' in report:
    problems.append('text overruns its box')
for p_ in problems:
    print('PROBLEM:', p_)
sys.exit(1 if problems else 0)
