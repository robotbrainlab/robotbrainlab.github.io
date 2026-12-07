"""The build-proof plot. It proves one thing: a picture a program saved reaches a page.

    cd labs && uv run python ch00-build-proof/plot.py

It is deterministic: no random numbers, so the picture is the same on every run.
"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).parent

xs = [x / 10 for x in range(-30, 31)]
ys = [(x - 1) ** 2 for x in xs]

# 378 pt is the book's text width; 4.6 in is a little under it.
fig, ax = plt.subplots(figsize=(4.6, 2.8))
ax.plot(xs, ys, color="black", linewidth=1.2)
ax.scatter([1], [0], color="black", zorder=3)
ax.set_xlabel("w")
ax.set_ylabel("loss")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
# A fixed creation date, so the file's bytes do not change from one run to the next.
fig.savefig(HERE / "bowl.pdf", metadata={"CreationDate": None})
print(f"lowest loss {min(ys):.2f} at w = {xs[ys.index(min(ys))]:.1f}")
