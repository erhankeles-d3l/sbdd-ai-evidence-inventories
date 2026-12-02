"""Figure 2 - prediction frequency vs equilibrium population (conceptual schematic).
All values are schematic; none is a measurement from a particular protein."""
import numpy as np, matplotlib as mpl, matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':13,
                     'axes.edgecolor':'#999999','axes.linewidth':1.0,
                     'mathtext.fontset':'dejavusans','text.color':'#333333',
                     'axes.labelcolor':'#333333','xtick.color':'#333333','ytick.color':'#333333'})
SLATE,PURPLE,GREEN,RED,GREY = '#40505e','#6c3fa0','#2e7d5b','#b03a2e','#bbbbbb'
DG   = [1.25, 0.00, 1.95]          # free energies, kT
FREQ = [0.50, 0.30, 0.20]          # predictor emission frequencies
POP  = [0.20, 0.70, 0.10]          # equilibrium populations

fig = plt.figure(figsize=(9.13, 6.33), dpi=300)
fig.patch.set_facecolor('white')
axA = fig.add_axes([0.085, 0.545, 0.245, 0.305])
axB = fig.add_axes([0.430, 0.545, 0.180, 0.305])
axC = fig.add_axes([0.735, 0.545, 0.180, 0.305])

# ---- (a) free-energy landscape ------------------------------------------------
C, s = 4.897, 0.22
A = [C - 1.25, C - 0.00, C - 1.95]
x = np.linspace(0.55, 3.45, 900)
y = C - sum(a*np.exp(-(x-c)**2/(2*s*s)) for a, c in zip(A, [1, 2, 3]))
axA.plot(x, y, color=PURPLE, lw=2.6, solid_capstyle='round')
axA.plot([1, 2, 3], DG, 'o', color=PURPLE, ms=6)
for xi, v in zip([1, 2, 3], DG):
    axA.text(xi, v-0.34, '%.2f' % v, color=PURPLE, fontsize=12, va='top', ha='center')
axA.set_ylabel('free energy (kT units)', fontsize=12)
axA.set_xlabel('state', fontsize=12); axA.set_xticks([1, 2, 3])
axA.set_ylim(-1.05, 5.1); axA.set_yticks([0, 2, 4])
for sp in ('top', 'right'): axA.spines[sp].set_visible(False)

# ---- (b),(c) bar panels -------------------------------------------------------
for ax, vals, col in ((axB, FREQ, SLATE), (axC, POP, PURPLE)):
    ax.bar([1, 2, 3], vals, width=0.62, color=col)
    for xi, v in zip([1, 2, 3], vals):
        ax.text(xi, v+0.035, '%.2f' % v, ha='center', fontsize=12.5)
    ax.set_ylim(0, 0.88); ax.set_xticks([1, 2, 3]); ax.set_yticks([])
    ax.set_xlabel('state', fontsize=12)
    for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)

# ---- panel headings -----------------------------------------------------------
for x0, lab, sub in ((0.085, '(a)', 'the free-energy landscape\nthe states actually sit in'),
                     (0.430, '(b)', 'frequency with which\na predictor emits each state'),
                     (0.720, '(c)', 'equilibrium population of\neach state')):
    fig.text(x0, 0.955, lab, fontsize=15, fontweight='bold')
    fig.text(x0+0.005, 0.945, sub, fontsize=11.5, va='top')

# ---- the crossed arrow between (b) and (c) ------------------------------------
fig.text(0.668, 0.775, 'no direct\nthermodynamic\nrelation', color=RED, fontsize=12,
         fontweight='bold', ha='center', va='top', linespacing=1.35)
fig.patches.append(FancyArrowPatch((0.618, 0.632), (0.718, 0.632), transform=fig.transFigure,
                   arrowstyle='-|>', mutation_scale=19, color=RED, lw=2.2))
fig.text(0.668, 0.632, '✕', color=RED, fontsize=25, fontweight='bold',
         ha='center', va='center')

# ---- reweighting bridge -------------------------------------------------------
for x0, lab in ((0.205, r'$\Delta G(i)$'), (0.520, r'$p_{\mathrm{gen}}(i)$')):
    fig.patches.append(FancyArrowPatch((x0, 0.452), (x0, 0.389), transform=fig.transFigure,
                       arrowstyle='-|>', mutation_scale=18, color=GREEN, lw=2.2))
    fig.text(x0+0.019, 0.421, lab, color=GREEN, fontsize=13.5, va='center')
box = FancyBboxPatch((0.075, 0.095), 0.665, 0.285, transform=fig.transFigure,
                     boxstyle='round,pad=0.012,rounding_size=0.02',
                     fc='white', ec=GREEN, lw=1.8)
fig.patches.append(box)
fig.text(0.4075, 0.337, 'the only bridge is an explicit reweighting step',
         color=GREEN, fontsize=14, fontweight='bold', ha='center')
fig.text(0.4075, 0.268, r'$w(i)\ \ \propto\ \ \exp[-\Delta G(i)\,/\,kT]\ \ /\ \ p_{\mathrm{gen}}(i)$',
         fontsize=16, ha='center')
fig.text(0.4075, 0.205,
         r'$\Delta G(i)$ comes from a free-energy calculation, a Markov state model'
         '\nor experimental restraints. Running the predictor more times'
         '\n' r'raises no $p_{\mathrm{gen}}(i)$ towards a Boltzmann weight.',
         fontsize=12.5, ha='center', va='top', linespacing=1.5)
fig.patches.append(FancyArrowPatch((0.740, 0.238), (0.950, 0.238), transform=fig.transFigure,
                   arrowstyle='-', color=GREEN, lw=2.2))
fig.patches.append(FancyArrowPatch((0.950, 0.238), (0.950, 0.620), transform=fig.transFigure,
                   arrowstyle='-', color=GREEN, lw=2.2))
fig.patches.append(FancyArrowPatch((0.950, 0.620), (0.919, 0.620), transform=fig.transFigure,
                   arrowstyle='-|>', mutation_scale=18, color=GREEN, lw=2.2))
fig.text(0.4075, 0.030, 'Conceptual schematic — not empirical data',
         fontsize=13.5, fontstyle='italic', fontweight='bold', ha='center')
fig.savefig('figures/figure2.png', dpi=300, facecolor='white')
print('wrote figures/figure2.png')
