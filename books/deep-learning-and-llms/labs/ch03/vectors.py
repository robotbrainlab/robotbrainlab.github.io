"""Chapters 1 and 2 again, with each list of six numbers as one vector."""
import numpy as np

km = np.array([1, 2, 3, 4, 6, 8])                      # the six distances
fare = np.array([5.2, 6.8, 9.1, 11.3, 14.6, 19.0])     # the six fares


def show(name, v):
    """Print a vector on one line, to at most two decimal places."""
    print(f"{name:<15}", "  ".join(f"{float(n):6.2f}" for n in v))


if __name__ == "__main__":
    print(f"km has {km.shape[0]} numbers; its shape is {km.shape}")
    print()

    # A number times a vector, and a number added to a vector.
    predicted = 2 * km + 3                 # line B from chapter 1
    error = predicted - fare               # one vector minus another
    show("km", km)
    show("2 x km", 2 * km)
    show("2 x km + 3", predicted)
    show("fare", fare)
    show("error", error)
    show("error x error", error * error)
    print()

    # The dot product: multiply slot by slot, then add up.
    print(f"error . error      = {error @ error:.2f}")
    print(f"sum(error x error) = {np.sum(error * error):.2f}")
    print(f"loss of line B     = {error @ error / len(fare):.4f}")
    print(f"length of error    = {np.sqrt(error @ error):.4f}")
    print()

    # Chapter 2's slope of the loss, at w = 1 with the height at 3.12.
    e = 1 * km + 3.12 - fare
    show("error at w = 1", e)
    show("error x km", e * km)
    print(f"error . km         = {e @ km:.2f}")
    print(f"slope of the loss  = {2 * (e @ km) / len(fare):.4f}")
    print()
    print(f"result loss-B: {error @ error / len(fare):.4f}")
    print(f"result length-B: {np.sqrt(error @ error):.4f}")
    print(f"result dot-e-km: {e @ km:.2f}")
    print(f"result slope-at-1: {2 * (e @ km) / len(fare):.4f}")
