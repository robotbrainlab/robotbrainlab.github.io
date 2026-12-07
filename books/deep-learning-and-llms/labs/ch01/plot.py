"""Draw the six trips with two lines, and the loss against the slope."""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: fit.py
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from fit import search
from loss import loss, predict
from trips import TRIPS

HERE = pathlib.Path(__file__).parent

_, _, tried = search(0.01)
best_loss, best_slope, best_height = tried[0]

# Picture 1: the trips, the flat line A, and the best line found.
kms = [km for km, _ in TRIPS]
fares = [fare for _, fare in TRIPS]
ends = [0, 9]
fig, ax = plt.subplots(figsize=(4.6, 3.0))
ax.scatter(kms, fares, color="black", zorder=3, label="the six trips")
ax.plot(ends, [predict(0, 11, km) for km in ends], color="grey",
        linestyle="--", linewidth=1.0, label="line A: fare = 11")
ax.plot(ends, [predict(best_slope, best_height, km) for km in ends],
        color="black", linewidth=1.2,
        label=f"best found: {best_slope} x km + {best_height}")
ax.set_xlabel("distance (km)")
ax.set_ylabel("fare")
ax.set_xlim(0, 9)
ax.set_ylim(0, 22)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(HERE / "line.pdf", metadata={"CreationDate": None})

# Picture 2: hold the height at the best one found; change only the slope.
slopes = [round(i * 0.01, 2) for i in range(401)]
losses = [loss(slope, best_height) for slope in slopes]
fig, ax = plt.subplots(figsize=(4.6, 2.8))
ax.plot(slopes, losses, color="black", linewidth=1.2)
ax.scatter([best_slope], [best_loss], color="black", zorder=3)
ax.set_xlabel(f"slope (the height is held at {best_height})")
ax.set_ylabel("loss")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "bowl.pdf", metadata={"CreationDate": None})

lowest = min(losses)
print(f"line.pdf: {len(TRIPS)} trips and 2 lines")
print(f"bowl.pdf: {len(slopes)} slopes, from {slopes[0]} to {slopes[-1]}")
print(f"  the loss at slope {slopes[0]}: {losses[0]:.2f}")
at = slopes[losses.index(lowest)]
print(f"  the lowest loss: {lowest:.4f}, at slope {at}")
print(f"  the loss at slope {slopes[-1]}: {losses[-1]:.2f}")
