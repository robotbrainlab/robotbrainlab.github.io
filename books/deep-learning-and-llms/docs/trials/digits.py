"""Read the MNIST digit files. Shared by the two trials.

The four .gz files are NOT in the repository: no licence has been checked for the book
(../HANDOVER.md, "Still open"). Point MNIST_DIR at the folder that holds them.
"""
import gzip, os
import numpy as np

DIR = os.environ.get("MNIST_DIR")


def _read(name, offset):
    with gzip.open(os.path.join(DIR, name), "rb") as fh:
        return np.frombuffer(fh.read(), dtype=np.uint8, offset=offset)


def load():
    """(train_x, train_y, test_x, test_y). Pictures are 784 numbers from 0 to 1."""
    if not DIR:
        raise SystemExit("set MNIST_DIR to the folder holding the four MNIST .gz files")
    tx = _read("train-images-idx3-ubyte.gz", 16).reshape(-1, 784).astype(np.float32) / 255
    ty = _read("train-labels-idx1-ubyte.gz", 8).astype(np.int64)
    vx = _read("t10k-images-idx3-ubyte.gz", 16).reshape(-1, 784).astype(np.float32) / 255
    vy = _read("t10k-labels-idx1-ubyte.gz", 8).astype(np.int64)
    return tx, ty, vx, vy
