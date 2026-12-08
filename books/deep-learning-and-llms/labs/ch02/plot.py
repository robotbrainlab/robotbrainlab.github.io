"""Two pictures: the slope of the bowl at one point, and three walks."""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: slope.py
# lab-depends: descend.py
# lab-depends: rates.py
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from descend import walk
from rates import RATES, STEPS
from slope import bowl, formula

HERE = pathlib.Path(__file__).parent

# Picture 1: the bowl, and the straight line that has its slope at w = 1.
ws = [round(i * 0.01, 2) for i in range(401)]
at = 1
steep = formula(at)
near = [0.5, 1.5]
fig, ax = plt.subplots(figsize=(4.6, 2.8))
ax.plot(ws, [bowl(w) for w in ws], color="black", linewidth=1.2,
        label="the loss")
ax.plot(near, [bowl(at) + steep * (w - at) for w in near], color="grey",
        linestyle="--", linewidth=1.0,
        label=f"a straight line with slope {steep:.1f}")
ax.scatter([at], [bowl(at)], color="black", zorder=3)
ax.set_xlabel("w (the height is held at 3.12)")
ax.set_ylabel("loss")
ax.set_ylim(-5, 90)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(HERE / "slope.pdf", metadata={"CreationDate": None})

# Picture 2: where each walk stands after each step. The largest rate is
# left out: it leaves the picture after a few steps. Its numbers are in
# the table that rates.py prints.
drawn = RATES[:3]
styles = ["dotted", "solid", "dashed"]
fig, ax = plt.subplots(figsize=(4.6, 3.0))
for rate, style in zip(drawn, styles):
    path = walk(1, rate, STEPS)
    ax.plot([step for step, _, _, _ in path], [w for _, w, _, _ in path],
            color="black", linestyle=style, linewidth=1.1,
            label=f"rate {rate}")
bottom = walk(1, 0.01, 200)[-1][1]
ax.axhline(bottom, color="grey", linewidth=0.6)
ax.set_xlabel("step")
ax.set_ylabel("w")
ax.set_xlim(0, STEPS)
ax.set_ylim(0.8, 3.0)
ax.set_xticks(range(0, STEPS + 1, 5))
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8, loc="upper right")
fig.tight_layout()
fig.savefig(HERE / "walks.pdf", metadata={"CreationDate": None})

print(f"slope.pdf: the bowl, and a line of slope {steep:.4f} at w = {at}")
print(f"walks.pdf: {len(drawn)} walks of {STEPS} steps each")
print(f"  the grey line is the bottom of the bowl, at w = {bottom:.4f}")
