"""Fit a straight line by trying values: every slope with every height."""
# lab-depends: trips.py
# lab-depends: loss.py
from loss import loss


def search(step):
    """Try every slope from 0 to 4 and every height from 0 to 6.

    Neighbouring values are `step` apart. Returns how many slopes and how
    many heights there were, and every line tried, lowest loss first.
    """
    slopes = [round(i * step, 2) for i in range(int(round(4 / step)) + 1)]
    heights = [round(i * step, 2) for i in range(int(round(6 / step)) + 1)]
    tried = []
    for slope in slopes:
        for height in heights:
            tried.append((loss(slope, height), slope, height))
    tried.sort()
    return len(slopes), len(heights), tried


def report(step, show):
    n_slopes, n_heights, tried = search(step)
    print(f"step {step}: {n_slopes} slopes x {n_heights} heights "
          f"= {len(tried):,} lines tried")
    print("    loss     slope   height")
    for value, slope, height in tried[:show]:
        print(f"  {value:8.4f}  {slope:6.2f}  {height:6.2f}")
    print()
    return tried


if __name__ == "__main__":
    coarse = report(0.5, 5)
    middle = report(0.1, 3)
    fine = report(0.01, 5)

    best_loss, best_slope, best_height = fine[0]
    km = 5
    print(f"the best line found: fare = {best_slope} x km + {best_height}")
    print(f"a trip of {km} km, which is not one of the six:")
    print(f"  {best_slope} x {km} + {best_height} "
          f"= {best_slope * km + best_height:.2f}")
    print()
    print(f"result coarse-tried: {len(coarse)}")
    print(f"result coarse-slope: {coarse[0][1]}")
    print(f"result coarse-height: {coarse[0][2]}")
    print(f"result coarse-loss: {coarse[0][0]:.4f}")
    print(f"result middle-tried: {len(middle)}")
    print(f"result fine-tried: {len(fine)}")
    print(f"result fine-slope: {best_slope}")
    print(f"result fine-height: {best_height}")
    print(f"result fine-loss: {best_loss:.4f}")
    print(f"result new-trip: {best_slope * km + best_height:.2f}")
    # Three numbers to adjust in place of two, each with as many values
    # as the slope had at the finest step:
    n_slopes = len({slope for _, slope, _ in fine})
    print(f"result values-each: {n_slopes}")
    print(f"result three-numbers: {n_slopes ** 3}")
