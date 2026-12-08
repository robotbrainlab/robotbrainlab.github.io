"""A grid of numbers, and the three things this chapter does with one."""
import numpy as np


def show(name, m):
    """Print a matrix, one row to a line."""
    print(f"{name}, shape {m.shape}:")
    for row in np.atleast_2d(m):
        print("   ", "  ".join(f"{float(n):6.1f}" for n in row))


if __name__ == "__main__":
    # Six trips, two inputs each: the distance, and the minutes it took.
    X = np.array([[1, 3],
                  [2, 5],
                  [3, 8],
                  [4, 10],
                  [6, 14],
                  [8, 20]])
    fare = np.array([5.2, 6.8, 9.1, 11.3, 14.6, 19.0])
    w = np.array([1.5, 0.2])     # 1.5 for each km, 0.2 for each minute
    b = 2.0                      # to get in

    show("X", X)
    show("w", w)
    print()

    # A matrix times a vector: one dot product for each row.
    predicted = X @ w + b
    print("X @ w, one row at a time:")
    for row in X:
        print(f"    {row[0]} x {w[0]} + {row[1]:2d} x {w[1]} = {row @ w:5.1f}")
    show("X @ w + b", predicted)
    error = predicted - fare
    show("error", error)
    print()

    # The transpose turns rows into columns.
    show("X transposed", X.T)
    show("X transposed @ error", X.T @ error)
    print()

    # A matrix times a matrix: every row of the first with every column
    # of the second.
    A = np.array([[2, 0, 1],
                  [1, 3, 0]])
    B = np.array([[1, 2],
                  [0, 1],
                  [4, 0]])
    show("A", A)
    show("B", B)
    show("A @ B", A @ B)
    show("B @ A", B @ A)
    print()

    # Shapes that do not fit are refused.
    try:
        A @ A
    except ValueError:
        print(f"A @ A is refused: {A.shape} cannot go with {A.shape}")
    print()

    # Two square matrices of one shape: the order still matters.
    C = np.array([[1, 2],
                  [0, 1]])
    D = np.array([[1, 0],
                  [3, 1]])
    show("C @ D", C @ D)
    show("D @ C", D @ C)
    print()
    print(f"result first-prediction: {predicted[0]:.1f}")
    print(f"result ab-top-left: {(A @ B)[0, 0]}")
    print(f"result ab-shape-rows: {(A @ B).shape[0]}")
    print(f"result ba-shape-rows: {(B @ A).shape[0]}")
