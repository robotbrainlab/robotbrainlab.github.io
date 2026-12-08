"""How long does a dot product of a million numbers take, each way?"""
# lab-no-seed: no random number is drawn; the two vectors are 0, 1, 2, ...
import time

import numpy as np

N = 1_000_000
xs = [i * 1.0 for i in range(N)]    # 0.0, 1.0, 2.0, ... in a Python list
ys = [i * 1.0 for i in range(N)]
a = np.array(xs)                    # the same numbers in a NumPy array
b = np.array(ys)


def with_loop():
    total = 0.0
    for x, y in zip(xs, ys):        # plain Python, over two lists
        total += x * y
    return total


def without():
    return a @ b


def seconds(f):
    start = time.perf_counter()
    f()
    return time.perf_counter() - start


if __name__ == "__main__":
    print(f"a dot product of {N:,} numbers, five times each way")
    with_loop(), without()      # once unmeasured: a first run is slow to start
    ratios = []
    for run in range(1, 6):
        slow, fast = seconds(with_loop), seconds(without)
        ratios.append(slow / fast)
        print(f"  run {run}: loop {slow:.4f} s, one line {fast:.5f} s,"
              f" {slow / fast:4.0f} times faster")
    same = abs(with_loop() - without()) / without() < 1e-9
    print(f"the two answers agree: {same}")
    print()
    print(f"result speedup: {min(ratios):.0f} to {max(ratios):.0f}")
