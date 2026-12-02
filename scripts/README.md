# Figure sources

Scripts that regenerate the figures in *From Static Folds to Validated Ensembles: Artificial
Intelligence in Structure-Based Drug Discovery*.

| Figure | Script | Notes |
|---|---|---|
| 1 | `build_figure1.py` | Inference chain. Eleven stations; the kinetic station is split into target-state kinetics (target chain) and binding kinetics (after affinity), per §3.3. |
| 2 | `build_figure2.py` | Conceptual schematic. All values schematic; none is a measurement. ΔG 0.00/1.25/1.95 kT and populations 0.70/0.20/0.10 satisfy the Boltzmann relation shown. |
| 3 | — | No build script is included; Supporting Methods S2 records its plotting assignments. |
| 4 | `build_figure4.py` | CACHE and CASP16 outcomes. Panel (b) plots mean LDDT-PLI and Kendall tau on separate scales because the two quantities are not comparable. |
| 5 | — | No build script is included; Supporting Methods S1 and S2 describe how it was built. |
| Graphical abstract | `build_graphical_abstract.py` | Writes `graphical_abstract.svg` (canvas 1328 x 640 = 13.0 x 6.27 cm; no title, the header carries the thesis). Four objects with their experimental checks from Figure 1 / Table 4 / Figure 3 (dashed = no inventoried method delivers it). Waffle = 'All five' row of Table 7, one square per method family: 32 retrospective (C0 26 + C1 6), 1 prospective (C2), 7 measured compound (C3), 2 cells or animal (C4), 2 not reported, 0 human outcome (C5). Panel 3 population bars (0.70/0.20/0.10) are schematic, as in Figure 2. `check_graphical_abstract.py` measures every label in headless Chrome, fails if one overruns its box, and audits the SVG for features Inkscape handles badly (markers, CSS, transforms, gradients). The SVG is built for editing in Inkscape: five layers (Background, Header, Cards, Connectors, Evidence), labelled groups with stable ids, live DejaVu Sans text, arrowheads as plain paths, 28-node protein outlines. Page 130 x 62.65 mm. |

`AF-O00329-F1-model_v6.pdb` (in this folder) is the AlphaFold DB model used in Figure 5 panel (a),
retrieved from https://alphafold.ebi.ac.uk/files/AF-O00329-F1-model_v6.pdb

Requirements: Python 3, matplotlib, numpy. Each script writes its PNG into this folder.

`build_graphical_abstract.py` needs no third-party package; it emits SVG. The distributed
`graphical_abstract.png` (5312 x 2560, ~1040 dpi at 13 cm) and `graphical_abstract.pdf`
(13.0 x 6.27 cm, fonts embedded) were rendered from that SVG with headless Chrome:

```
python3 build_graphical_abstract.py
python3 check_graphical_abstract.py      # exits 1 on any text overrun
google-chrome --headless --force-device-scale-factor=4 --window-size=1328,640 \
    --screenshot=graphical_abstract.png file://$PWD/wrap.html    # img at 1328x640 px
google-chrome --headless --no-pdf-header-footer \
    --print-to-pdf=graphical_abstract.pdf file://$PWD/print.html # @page 13cm 6.265cm
```


Inkscape export: File > Save a Copy > PDF, with text kept as text (fonts embedded) or converted to paths; for PNG, Export at 600 dpi gives ~3070 px, above Elsevier's 1328 px minimum.
