"""Walk downhill: move w a small step against the slope of the loss."""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: slope.py
from loss import loss
from slope import HEIGHT, bowl, formula


def walk(start, rate, steps):
    """Take `steps` updates. Returns each place: (step, w, slope, loss)."""
    w = start
    path = []
    for step in range(steps + 1):
        steep = formula(w)              # the slope of the loss, here
        path.append((step, w, steep, bowl(w)))
        if step < steps:
            w = w - rate * steep        # the update
    return path


def show(path, which):
    print("  step         w   slope of the loss      loss")
    for step, w, steep, value in path:
        if step in which:
            print(f"  {step:4d}  {w:8.4f}  {steep:18.4f}  {value:8.4f}")


if __name__ == "__main__":
    rate, steps = 0.01, 20
    print(f"start at w = 1, learning rate {rate}, {steps} updates")
    path = walk(1, rate, steps)
    show(path, [0, 1, 2, 3, 4, 5, 10, 15, 20])
    print()
    print(f"start at w = 3, learning rate {rate}, {steps} updates")
    other = walk(3, rate, steps)
    show(other, [0, 1, 2, 3, 4, 5, 10, 15, 20])
    print()

    # The walk moved w only. Is the place it ended the lowest loss of all?
    # Nudge the OTHER parameter, the height, and see.
    end_w = path[-1][1]
    here = loss(end_w, HEIGHT)
    nudged = loss(end_w, HEIGHT + 0.001)
    print(f"at the end, w = {end_w:.4f} and the height is {HEIGHT}")
    print(f"  the loss there:               {here:.7f}")
    print(f"  with the height 0.001 higher: {nudged:.7f}")
    print(f"  raising the height lowers the loss: {nudged < here}")
    print()
    end, far = path[-1], other[-1]
    print(f"result first-step: {path[1][1]:.4f}")
    print(f"result end-from-1: {end[1]:.4f}")
    print(f"result end-from-3: {far[1]:.4f}")
    print(f"result end-loss: {end[3]:.4f}")
    print(f"result end-slope: {abs(end[2]):.4f}")
    print(f"result updates: {steps}")
