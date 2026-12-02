"""Figure 1 - the inference chain of AI-driven structure-based drug discovery.

Rebuild of the original schematic. The one substantive change is that the single
'Kinetic model' station has been split into the two quantities Section 3.3
distinguishes: interconversion between target states, which sits on the target
representation chain, and ligand association/dissociation, which can only be
characterised once a pose and a complex exist and therefore follows Affinity."""
import matplotlib as mpl, matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
mpl.rcParams.update({'font.family':'DejaVu Sans','text.color':'#3a3a3a'})
SLATE,PURPLE,GREEN,RED,GOLD,NAVY = '#40505e','#6c3fa0','#2e7d5b','#b03a2e','#b07d12','#1f4e79'

fig = plt.figure(figsize=(13.70, 13.81), dpi=200); fig.patch.set_facecolor('white')
ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis('off')

def box(cx, cy, w, h, label, fill, edge=None, tcol='white', fs=14.5):
    ax.add_patch(FancyBboxPatch((cx-w/2, cy-h/2), w, h,
        boxstyle='round,pad=0.0,rounding_size=0.9',
        fc=fill, ec=edge or fill, lw=2.2, zorder=3))
    ax.text(cx, cy, label, ha='center', va='center', color=tcol,
            fontsize=fs, fontweight='bold', zorder=4, linespacing=1.25)
def arrow(x0, y0, x1, y1, col='#2b2b2b', ls='-', lw=2.4, ms=17):
    ax.add_patch(FancyArrowPatch((x0,y0),(x1,y1), arrowstyle='-|>', mutation_scale=ms,
                 color=col, lw=lw, linestyle=ls, zorder=2, shrinkA=0, shrinkB=0))
def note(x, y, s, col, fs=13, va='top'):
    ax.text(x, y, s, ha='center', va=va, color=col, fontsize=fs, linespacing=1.3, zorder=4)

BW, BH = 15.4, 5.4
# ---------------- top row : target representation chain ----------------
topy = 84.0
xs = [10.0, 28.2, 46.4, 64.6, 82.8]
box(46.4, 96.5, 16.0, 5.4, 'Experimental\nstructure', 'white', '#40505e', '#3a3a3a')
arrow(46.4, 93.6, 46.4, 86.9, col='#9aa3ab', ls=(0,(4,3)), lw=2.2)
box(xs[0], topy, BW, BH, 'Sequence',            'white',  '#40505e', '#3a3a3a')
box(xs[1], topy, BW, BH, 'Predicted\nstructure', SLATE)
box(xs[2], topy, BW, BH, 'Conformer\nset',       SLATE)
box(xs[3], topy, BW, BH, 'Weighted\nensemble',   PURPLE)
box(xs[4], topy, BW, BH, 'Target-state\nkinetics','white', PURPLE, PURPLE)
for a_, b_ in zip(xs, xs[1:]): arrow(a_+BW/2+0.4, topy, b_-BW/2-0.4, topy)
for x, s in zip([(xs[0]+xs[1])/2,(xs[1]+xs[2])/2,(xs[2]+xs[3])/2,(xs[3]+xs[4])/2],
                ['learned fold\nprior','input or seed\nperturbation',
                 'reweighting by\nphysics or data','rates from a\ndynamical model']):
    note(x, topy+7.4, s, GREEN)
for x, s in zip(xs[1:], ['solution conditions,\npartners, modifications','no thermodynamic\nweight is attached',
                         'force-field and\nsampling error enters','rates inherit the\nsampling error']):
    note(x-9.1, topy-4.2, s, RED)
for x, g, n in zip(xs[1:4], ['held-out accuracy\n(CASP, CAMEO)','coverage of a\nreference set','convergence\nagainst long MD'],
                   ['crystallography,\ncryo-EM, NMR','multi-conformer\ncrystallography','NMR relaxation,\nRDC, DEER, SAXS']):
    note(x, topy-10.0, g, GOLD); note(x, topy-15.6, n, NAVY)
note(xs[4], topy-10.0, 'no method in the\ninventories delivers\nthis object', PURPLE)

# ---------------- wrap-around connector ----------------
ax.plot([xs[4]+BW/2, 96.5, 96.5], [topy, topy, 60.0], color='#40505e', lw=2.4, zorder=2)
ax.plot([96.5, 3.0], [60.0, 60.0], color='#40505e', lw=2.4, zorder=2)
arrow(3.0, 60.0, 3.0, 47.0)
note(46.4, 57.3, 'geometric and learned recognition', GREEN)
note(46.4, 52.3, 'one state stands in for the population', RED)

# ---------------- bottom row : ligand chain ----------------
boty = 41.0
bw = 13.2
xb = [9.6, 25.8, 42.0, 58.2, 74.4, 90.6]
labels = ['Site','Pose','Affinity','Binding\nkinetics','Molecule','Decision']
fills  = [SLATE,SLATE,SLATE,'white',SLATE,SLATE]
for x, l, f in zip(xb, labels, fills):
    if f == 'white': box(x, boty, bw, BH, l, 'white', PURPLE, PURPLE, fs=14)
    else:            box(x, boty, bw, BH, l, f, fs=14.5)
for a_, b_ in zip(xb, xb[1:]): arrow(a_+bw/2+0.4, boty, b_-bw/2-0.4, boty)
for x, s in zip([(xb[i]+xb[i+1])/2 for i in range(5)],
                ['a ligand placed\nand scored','scoring or free-\nenergy calculation',
                 'the same complex,\nresolved in time','generation under\na synthesis prior',
                 'selection, synthesis\nand assay']):
    note(x, boty+6.6, s, GREEN, fs=12.5)
for x, s in zip(xb, ['the pocket is held\nnear one conformer','a surrogate replaces\nthe measurement',
                     '$K_d = k_{off}/k_{on}$:\nthe constant is derived\nfrom the rates','no inventoried method\ndelivers this object',
                     'chemistry that cannot\nbe made is discarded','one endpoint stands\nin for efficacy']):
    note(x, boty-4.2, s, RED if 'no inventoried' not in s else PURPLE, fs=12.5)
for x, g in zip(xb, ['pocket-detection\nbenchmark','redocking RMSD,\nPoseBusters','retrospective\ncorrelation, FEP',
                     'none in the\ninventories','retrosynthesis\nand SA scores','none']):
    note(x, boty-10.6, g, GOLD, fs=12.5)
for x, n in zip(xb, ['fragment\nscreening','a co-crystal\nstructure','ITC, SPR, enzyme\nor cell assay',
                     'SPR or kinetic\nbinding assay','the molecule made\nand assayed','cellular, in vivo\nor clinical outcome']):
    note(x, boty-16.2, n, NAVY, fs=12.5)

# ---------------- legend ----------------
y0 = 17.0
ax.text(3.0, y0+2.4, 'above each solid arrow: what the step adds', color=GREEN, fontsize=14)
ax.text(3.0, y0+0.1, 'below each solid arrow: what it assumes away, or the error it admits',
        color=RED, fontsize=14)
def key(x, y, fc, ec, txt, tc='#3a3a3a'):
    ax.add_patch(FancyBboxPatch((x, y-1.0), 3.0, 2.0, boxstyle='round,pad=0,rounding_size=0.25',
                 fc=fc, ec=ec, lw=2.0, zorder=3))
    ax.text(x+4.0, y, txt, va='center', fontsize=13.5, color=tc)
key(3.0, y0-3.4, 'white', '#40505e', 'entry point')
key(20.0, y0-3.4, SLATE, SLATE,      'step on the chain')
key(43.0, y0-3.4, PURPLE, PURPLE,    'thermodynamically weighted or kinetic object')
key(3.0, y0-6.6, GOLD, GOLD,         'under each station: the computational check')
key(43.0, y0-6.6, NAVY, NAVY,        'the experimental measurement that adjudicates it')
key(3.0, y0-9.8, 'white', PURPLE,    'hollow fill: a station the inventories do not reach')
ax.text(3.0, y0-12.6, 'dashed: a second entry to the chain, an experimental structure',
        color='#9aa3ab', fontsize=13.5, va='center')
fig.savefig('figures/figure1.png', dpi=200, facecolor='white')
print('wrote figures/figure1.png')
