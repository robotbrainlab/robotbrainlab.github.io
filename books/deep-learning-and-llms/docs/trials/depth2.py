"""Trial 1, second run. Two things the first run (depth.py) could not say.

1. IS THE DEEP NETWORK WORSE, OR ONLY SLOWER? depth.py stopped every network after 10
   epochs at one learning rate. A network that ends higher at a fixed budget may only
   need longer, or a different step size. So here: 30 epochs, two learning rates, and
   the training loss read after epochs 10, 20 and 30.

2. DOES A SKIP CONNECTION FIX IT? depth.py's residual arm had no normalisation. Adding
   each layer's output to its input with nothing to keep the sum in range let the
   numbers grow at every layer, and the runs gave nan from depth 10. That arm tested a
   badly built network, not the skip connection. Here the residual arm is the norm arm
   with the skip added, so the skip is the ONE thing that differs between the two arms.

It runs on the processor, several cells at a time, because a width-64 network is too
small for the graphics processor to help (measured: 3.6 s an epoch on either).

    MNIST_DIR=... uv run --project ../../labs python depth2.py > depth2.out
"""
import sys, time
from multiprocessing import Pool
import numpy as np
import torch
import torch.nn as nn

import digits

WIDTH, N_TRAIN, EPOCHS, BATCH = 64, 20000, 30, 100
DEPTHS = [2, 20, 56]
LRS = [0.01, 0.05]
ARMS = ["norm", "norm+skip"]
SEEDS = [0, 1, 2]
READ_AT = [10, 20, 30]


class Net(nn.Module):
    def __init__(self, depth, skip):
        super().__init__()
        self.skip = skip
        self.first = nn.Linear(784, WIDTH)
        self.hidden = nn.ModuleList(nn.Linear(WIDTH, WIDTH) for _ in range(depth - 1))
        self.norms = nn.ModuleList(nn.BatchNorm1d(WIDTH) for _ in range(depth))
        self.last = nn.Linear(WIDTH, 10)
        for layer in [self.first, *self.hidden]:
            nn.init.kaiming_normal_(layer.weight, nonlinearity="relu")
            nn.init.zeros_(layer.bias)

    def forward(self, x):
        h = torch.relu(self.norms[0](self.first(x)))
        for i, layer in enumerate(self.hidden):
            z = torch.relu(self.norms[i + 1](layer(h)))
            h = h + z if self.skip else z
        return self.last(h)


def cell(args):
    """One (arm, depth, lr): three seeds. Returns the train loss at each reading."""
    arm, depth, lr = args
    torch.set_num_threads(2)
    tx, ty, _vx, _vy = digits.load()
    tx, ty = torch.from_numpy(tx[:N_TRAIN]), torch.from_numpy(ty[:N_TRAIN])
    started, out = time.time(), []
    for seed in SEEDS:
        torch.manual_seed(seed)
        net = Net(depth, arm == "norm+skip")
        opt = torch.optim.SGD(net.parameters(), lr=lr, momentum=0.9)
        order = torch.Generator().manual_seed(seed)
        readings = []
        for epoch in range(1, EPOCHS + 1):
            net.train()
            perm = torch.randperm(N_TRAIN, generator=order)
            for i in range(0, N_TRAIN, BATCH):
                idx = perm[i:i + BATCH]
                loss = nn.functional.cross_entropy(net(tx[idx]), ty[idx])
                opt.zero_grad()
                loss.backward()
                opt.step()
            if epoch in READ_AT:
                net.eval()
                with torch.no_grad():
                    readings.append(nn.functional.cross_entropy(net(tx), ty).item())
        out.append(readings)
    print(f"  ({arm} depth {depth} lr {lr}: {time.time() - started:.0f} s)", file=sys.stderr)
    return args, out


def main():
    cells = [(a, d, lr) for a in ARMS for d in DEPTHS for lr in LRS]
    with Pool(4) as pool:
        table = dict(pool.map(cell, cells))
    print(f"torch {torch.__version__} on the processor; width {WIDTH}, {N_TRAIN} training "
          f"pictures, batch {BATCH}, SGD momentum 0.9, seeds {SEEDS}")
    print("each cell: training loss on all the training pictures, lowest to highest of "
          "three seeds")
    print()
    print(f"{'arm':<11}{'depth':>6}{'lr':>6}" + "".join(f"{'after ' + str(e):>22}" for e in READ_AT))
    for arm in ARMS:
        for depth in DEPTHS:
            for lr in LRS:
                runs = table[arm, depth, lr]
                cols = ""
                for k in range(len(READ_AT)):
                    v = [r[k] for r in runs]
                    cols += f"{min(v):>12.4f} to {max(v):<6.4f}"
                print(f"{arm:<11}{depth:>6}{lr:>6}{cols}")
        print()

    def best(arm, depth):
        """The better learning rate for this network, judged at the last reading."""
        return min(LRS, key=lambda lr: np.mean([r[-1] for r in table[arm, depth, lr]]))

    print("1. With the better of the two learning rates for each, after 30 epochs:")
    for arm in ARMS:
        a, b = best(arm, DEPTHS[0]), best(arm, DEPTHS[-1])
        s = [r[-1] for r in table[arm, DEPTHS[0], a]]
        d = [r[-1] for r in table[arm, DEPTHS[-1], b]]
        verdict = ("the deep one is still WORSE, outside the spread" if min(d) > max(s)
                   else "the deep one is BETTER, outside the spread" if max(d) < min(s)
                   else "the two overlap")
        print(f"   {arm:<10} depth {DEPTHS[0]} (lr {a}): {min(s):.4f} to {max(s):.4f}   "
              f"depth {DEPTHS[-1]} (lr {b}): {min(d):.4f} to {max(d):.4f}   {verdict}")
    print("2. Is the deep network still getting better between epoch 20 and epoch 30?")
    for arm in ARMS:
        lr = best(arm, DEPTHS[-1])
        runs = table[arm, DEPTHS[-1], lr]
        falls = sum(1 for r in runs if r[2] < r[1])
        print(f"   {arm:<10} depth {DEPTHS[-1]} (lr {lr}): the loss fell in {falls} of "
              f"{len(runs)} runs, from {np.mean([r[1] for r in runs]):.4f} to "
              f"{np.mean([r[2] for r in runs]):.4f} on average")
    print("3. At depth 56, does the skip connection help, outside the spread?")
    for lr in LRS:
        n = [r[-1] for r in table["norm", DEPTHS[-1], lr]]
        k = [r[-1] for r in table["norm+skip", DEPTHS[-1], lr]]
        verdict = "YES" if max(k) < min(n) else "no"
        print(f"   lr {lr}: without {min(n):.4f} to {max(n):.4f}   with {min(k):.4f} to "
              f"{max(k):.4f}   {verdict}")


if __name__ == "__main__":
    main()
