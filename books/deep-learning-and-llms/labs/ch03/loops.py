"""The same two numbers, with a loop and without one."""
import numpy as np

KM = [1, 2, 3, 4, 6, 8]
FARE = [5.2, 6.8, 9.1, 11.3, 14.6, 19.0]


def loss_loop(w, b):
    """Chapter 1's loss: one trip at a time."""
    total = 0.0
    for km, fare in zip(KM, FARE):
        error = w * km + b - fare
        total += error ** 2
    return total / len(KM)


def slope_loop(w, b):
    """Chapter 2's slope of the loss: one trip at a time."""
    total = 0.0
    for km, fare in zip(KM, FARE):
        error = w * km + b - fare
        total += 2 * error * km
    return total / len(KM)


km = np.array(KM)
fare = np.array(FARE)


def loss_vector(w, b):
    """The same loss: all six trips in each line."""
    error = w * km + b - fare
    return error @ error / len(km)


def slope_vector(w, b):
    """The same slope: all six trips in each line."""
    error = w * km + b - fare
    return 2 * (error @ km) / len(km)


if __name__ == "__main__":
    print("                         with a loop   without")
    print(f"loss of line B       {loss_loop(2, 3):15.4f}"
          f"  {loss_vector(2, 3):8.4f}")
    print(f"slope at w = 1       {slope_loop(1, 3.12):15.4f}"
          f"  {slope_vector(1, 3.12):8.4f}")
    same = (abs(loss_loop(2, 3) - loss_vector(2, 3)) < 1e-12
            and abs(slope_loop(1, 3.12) - slope_vector(1, 3.12)) < 1e-12)
    print(f"the two ways agree: {same}")
    print()
    print(f"result loss: {loss_vector(2, 3):.4f}")
    print(f"result slope: {slope_vector(1, 3.12):.4f}")
