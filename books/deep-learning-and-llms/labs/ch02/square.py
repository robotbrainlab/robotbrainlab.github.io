"""The slope of a curve at one point, from a table of small differences."""


def square(x):
    return x * x


def differences(f, x, steps):
    """For each small step h: how far f rises over that step, divided by h."""
    rows = []
    for h in steps:
        rise = f(x + h) - f(x)
        rows.append((h, rise, rise / h))
    return rows


def show(x):
    print(f"y = x squared, at x = {x}, where y = {square(x)}")
    print("       step h         rise    rise / h")
    for h, rise, slope in differences(square, x, [1, 0.1, 0.01, 0.001]):
        print(f"  {h:11.3f}  {rise:11.6f}  {slope:10.3f}")
    print()


if __name__ == "__main__":
    show(3)
    show(5)
    last = differences(square, 3, [0.001])[0][2]
    print(f"result slope-at-3: {last:.3f}")
