"""The same walk at four learning rates, on this one bowl."""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: slope.py
# lab-depends: descend.py
from descend import walk

STEPS = 20
RATES = [0.001, 0.01, 0.04, 0.05]


def verdict(path):
    """Describe a walk from its own numbers, so the words cannot go stale."""
    losses = [value for _, _, _, value in path]
    slopes = [steep for _, _, steep, _ in path]
    rose = sum(1 for a, b in zip(losses, losses[1:]) if b > a)
    flips = sum(1 for a, b in zip(slopes, slopes[1:]) if a * b < 0)
    if losses[-1] > losses[0]:
        kind = "worse than the start"
    elif losses[-1] > 0.1:
        kind = "loss still above 0.1"
    else:
        kind = "loss below 0.1"
    return rose, flips, kind


if __name__ == "__main__":
    shown = [0, 1, 2, 3, 5, 10, 20]
    walks = {rate: walk(1, rate, STEPS) for rate in RATES}
    heads = "".join(f"{'rate ' + str(rate):>13}" for rate in RATES)

    print("w after each update, starting from w = 1")
    print("  step" + heads)
    for step in shown:
        row = "".join(f"{walks[rate][step][1]:13.4f}" for rate in RATES)
        print(f"  {step:4d}" + row)
    print()
    print("the loss after each update")
    print("  step" + heads)
    for step in shown:
        row = "".join(f"{walks[rate][step][3]:13.4f}" for rate in RATES)
        print(f"  {step:4d}" + row)
    print()
    print(f"what happened in {STEPS} updates")
    print("   rate  loss rose  crossed the bottom")
    for rate in RATES:
        rose, flips, kind = verdict(walks[rate])
        print(f"  {rate:5.3f}  {rose:4d} times  {flips:6d} times   {kind}")
    print()
    for rate in RATES:
        rose, flips, _ = verdict(walks[rate])
        name = str(rate).replace("0.", "")
        print(f"result end-{name}: {walks[rate][-1][1]:.4f}")
        print(f"result loss-{name}: {walks[rate][-1][3]:.4f}")
        print(f"result rose-{name}: {rose}")
        print(f"result crossed-{name}: {flips}")
