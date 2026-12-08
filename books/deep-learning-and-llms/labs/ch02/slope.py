"""The slope of the loss, two ways: measured, and from a formula."""
# lab-depends: trips.py
# lab-depends: loss.py
from loss import loss, predict
from trips import TRIPS

HEIGHT = 3.12   # the starting height is held here, where chapter 1 found it


def bowl(w):
    """The loss with the height held still. One number in, one number out."""
    return loss(w, HEIGHT)


def measured(w, h):
    """Take a small step h and see how far the loss rises, divided by h."""
    return (bowl(w + h) - bowl(w)) / h


def formula(w):
    """Twice the error times the distance, averaged over the trips."""
    total = 0.0
    for km, fare in TRIPS:
        error = predict(w, HEIGHT, km) - fare
        total += 2 * error * km
    return total / len(TRIPS)


def direction(value):
    """Say in words which way the loss goes as w is raised."""
    if abs(value) < 0.5:
        return "nearly flat"
    return "the loss rises" if value > 0 else "the loss falls"


if __name__ == "__main__":
    w = 1
    print(f"the loss at w = {w}: {bowl(w):.4f}")
    print("measured, with smaller and smaller steps:")
    print("       step h    rise / h")
    for h in [0.1, 0.01, 0.001, 0.0001]:
        print(f"  {h:11.4f}  {measured(w, h):10.4f}")
    print()

    print(f"from the formula, at w = {w}:")
    print("    km    fare   error   2 x error x km")
    for km, fare in TRIPS:
        error = predict(w, HEIGHT, km) - fare
        print(f"  {km:4d}  {fare:6.1f}  {error:+6.2f}  {2 * error * km:15.2f}")
    print(f"  added up:           {formula(w) * len(TRIPS):15.2f}")
    print(f"  divided by {len(TRIPS)} trips:  {formula(w):15.4f}")
    print()

    # The two routes must agree. If the formula had a wrong sign, this stops.
    gap = abs(measured(w, 0.0001) - formula(w))
    assert gap < 0.01, "the formula and the table disagree"

    print("the slope of the loss at five values of w:")
    print("       w   slope of the loss")
    for w in [0, 1, 1.97, 3, 4]:
        value = formula(w)
        print(f"  {w:6.2f}  {value:18.4f}   {direction(value)}")
    print()
    print(f"result measured-at-1: {measured(1, 0.0001):.4f}")
    print(f"result formula-at-1: {formula(1):.4f}")
    print(f"result gap-at-1: {abs(measured(1, 0.0001) - formula(1)):.4f}")
    print(f"result formula-at-3: {formula(3):.4f}")
    print(f"result formula-at-best: {formula(1.97):.4f}")
