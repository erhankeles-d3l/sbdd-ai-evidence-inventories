"""Figure 4 - reported prospective outcomes and assessor baselines.
Values transcribed from the sources cited in main-text Section 6.1; see Supporting Methods S3."""
import numpy as np, matplotlib as mpl, matplotlib.pyplot as plt
from matplotlib.patches import Patch
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':12.5,
                     'axes.edgecolor':'#8a8a8a','axes.linewidth':1.0,
                     'mathtext.fontset':'dejavusans','text.color':'#1a1a1a',
                     'axes.labelcolor':'#1a1a1a','xtick.color':'#1a1a1a','ytick.color':'#1a1a1a'})
NAVY,GREY,GOLD,MID = '#12395e','#b9c2cc','#b07c1e','#8a8a8a'

fig = plt.figure(figsize=(13.70, 7.556), dpi=200); fig.patch.set_facecolor('white')
fig.text(0.030, 0.985,
 'CACHE #1 reports confirmed series; its rate is not plotted. CACHE #2 and #3 use compound-level\n'
 'endpoints with different assay pipelines. CASP16 compares blinded entries with assessors’ post-hoc\n'
 'baselines. These are reported outcomes, not a controlled comparison of method classes.',
 fontsize=12.5, va='top', linespacing=1.45)

fig.legend(handles=[Patch(fc=NAVY,label='reported compound-level yield'),
                    Patch(fc=GREY,label='best submission'),
                    Patch(fc=GOLD,label='reference set by the assessors')],
           loc='upper left', bbox_to_anchor=(0.030,0.868), ncol=3, frameon=False,
           handlelength=1.5, handleheight=1.0, columnspacing=1.8, fontsize=12.5)

# ---------------- panel (a) : CACHE rounds ----------------
axA = fig.add_axes([0.075, 0.215, 0.395, 0.520])
yields = [np.nan, 0.7, 1.6]
axA.bar([0,1,2], [0 if np.isnan(v) else v for v in yields], width=0.52,
        color=[ '#ffffff', NAVY, NAVY])
for x,v in ((1,0.7),(2,1.6)):
    axA.text(x, v+0.09, '%.1f%%'%v, ha='center', fontsize=14, fontweight='bold', color=NAVY)
axA.axhline(2.0, ls=(0,(6,4)), color=GOLD, lw=2.0)
axA.text(0.02, 2.09, 'two per cent', color=GOLD, fontsize=12.5, transform=axA.get_yaxis_transform())
axA.text(0, 0.95, '7 confirmed series,\nno per-compound\nrate reported', ha='center', va='top',
         fontsize=12, color=MID, fontstyle='italic', linespacing=1.4)
axA.text(1, 3.05, 'best analogue\n770 nM after\nhit expansion', ha='center', va='top',
         fontsize=12, color=MID, linespacing=1.4)
axA.text(2, 3.05, '28 advanced;\n3 rescued hits\nexcluded', ha='center', va='top',
         fontsize=12, color=MID, linespacing=1.4)
axA.set_ylim(0, 3.45); axA.set_xlim(-0.6, 2.6)
axA.set_yticks([0,0.5,1.0,1.5,2.0,2.5,3.0])
axA.set_ylabel('reported yield, % of compounds nominated', fontsize=12.5)
axA.set_xticks([0,1,2])
axA.set_xticklabels(['CACHE #1\nLRRK2 WDR\n1955 nominated\n7 series confirmed',
                     'CACHE #2\nNsp13 helicase\n1957 nominated\n13 confirmed',
                     'CACHE #3\nNsp3 Mac1\n1739 nominated\n28 advanced'], fontsize=11.5, linespacing=1.4)
axA.grid(axis='y', color='#e9e9e9', lw=1.0); axA.set_axisbelow(True)
for sp in ('top','right'): axA.spines[sp].set_visible(False)
fig.text(0.075, 0.775, '(a) Prospective hit-finding: three CACHE rounds', fontsize=13.5)

# ------- panel (b) : CASP16, two quantities on SEPARATE axes -------
fig.text(0.600, 0.775, '(b) CASP16, the pharmaceutical round', fontsize=13.5)
axP = fig.add_axes([0.740, 0.470, 0.225, 0.225])      # pose  : mean LDDT-PLI
axP.barh([1,0], [0.69, 0.80], height=0.56, color=[GREY, GOLD])
for y,v in ((1,0.69),(0,0.80)):
    axP.text(v+0.025, y, '%.2f'%v, va='center', fontsize=14, fontweight='bold')
axP.set_yticks([1,0]); axP.set_yticklabels(['Best entrant','Assessors’ AlphaFold3\nbaseline'],
                                           fontsize=12, linespacing=1.3)
axP.set_xlim(0,1.0); axP.set_xticks([0,0.2,0.4,0.6,0.8,1.0])
axP.set_xlabel('mean LDDT-PLI  (pose accuracy)', fontsize=12)
axP.grid(axis='x', color='#e9e9e9', lw=1.0); axP.set_axisbelow(True)
for sp in ('top','right','left'): axP.spines[sp].set_visible(False)

axT = fig.add_axes([0.740, 0.215, 0.225, 0.095])      # affinity : Kendall tau
axT.barh([0], [0.39], height=0.42, color=GREY)
axT.text(0.415, 0, '0.39', va='center', fontsize=14, fontweight='bold')
axT.plot([0.73,0.73], [-0.42,0.42], color=GOLD, lw=3.0)
axT.text(0.73, 0.52, 'ceiling 0.73', color=GOLD, fontsize=11.5, ha='center', va='bottom')
axT.set_yticks([0]); axT.set_yticklabels(['Weighted maximum'], fontsize=12)
axT.set_xlim(0,1.0); axT.set_xticks([0,0.2,0.4,0.6,0.8,1.0])
axT.set_xlabel('Kendall τ  (affinity ranking)', fontsize=12)
axT.grid(axis='x', color='#e9e9e9', lw=1.0); axT.set_axisbelow(True)
for sp in ('top','right','left'): axT.spines[sp].set_visible(False)
fig.text(0.600, 0.085, 'The two panels use different scales and are not comparable.',
         fontsize=11.5, fontstyle='italic', color=MID)
fig.savefig('figures/figure4.png', dpi=200, facecolor='white')
print('wrote figures/figure4.png')
