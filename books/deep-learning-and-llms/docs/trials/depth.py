"""Trial 1 (TOC chapters 21 and 25): does a deeper network TRAIN worse on the digits?

The claim to test is about TRAINING loss, not test accuracy: a deeper plain network that
ends with a HIGHER training loss is not overfitting, it is harder to optimise. That is
the observation chapter 21 opens with.

One thing changes inside each arm: the depth. Width, data, batch order, steps, learning
rate and the starting rule are the same. Three arms, because a reviewer warned that good
starting values and normalisation may remove the effect:

    plain      linear + ReLU, He starting values, nothing else
    norm       the same, with batch normalisation after every linear layer
    residual   the same as plain, with a skip connection around every hidden layer

Every cell is three seeds, and the spread is printed beside the mean, so a difference
can be read against the run-to-run noise (GATES.md section 3.2).

    MNIST_DIR=... uv run --project ../../labs python depth.py > depth.out
"""
import sys, time
import numpy as np
import torch
import torch.nn as nn

import digits

DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"
WIDTH, N_TRAIN, EPOCHS, BATCH, LR = 64, 20000, 10, 100, 0.05
DEPTHS = [2, 5, 10, 20, 30, 56]      # hidden layers
ARMS = ["plain", "norm", "residual"]
SEEDS = [0, 1, 2]


class Net(nn.Module):
    def __init__(self, depth, arm):
        super().__init__()
        self.arm = arm
        self.first = nn.Linear(784, WIDTH)
        self.hidden = nn.ModuleList(nn.Linear(WIDTH, WIDTH) for _ in range(depth - 1))
        self.norms = nn.ModuleList(nn.BatchNorm1d(WIDTH) for _ in range(depth)) \
            if arm == "norm" else None
        self.last = nn.Linear(WIDTH, 10)
        for layer in [self.first, *self.hidden]:
            nn.init.kaiming_normal_(layer.weight, nonlinearity="relu")
            nn.init.zeros_(layer.bias)

    def forward(self, x):
        h = self.first(x)
        if self.norms is not None:
            h = self.norms[0](h)
        h = torch.relu(h)
        for i, layer in enumerate(self.hidden):
            z = layer(h)
            if self.norms is not None:
                z = self.norms[i + 1](z)
            z = torch.relu(z)
            h = h + z if self.arm == "residual" else z
        return self.last(h)


def run(depth, arm, seed, tx, ty, vx, vy):
    torch.manual_seed(seed)
    net = Net(depth, arm).to(DEVICE)
    opt = torch.optim.SGD(net.parameters(), lr=LR, momentum=0.9)
    order = torch.Generator().manual_seed(seed)       # the batch order, same in every arm
    for _ in range(EPOCHS):
        net.train()
        perm = torch.randperm(N_TRAIN, generator=order).to(DEVICE)
        for i in range(0, N_TRAIN, BATCH):
            idx = perm[i:i + BATCH]
            loss = nn.functional.cross_entropy(net(tx[idx]), ty[idx])
            opt.zero_grad()
            loss.backward()
            opt.step()
    net.eval()
    with torch.no_grad():
        out = net(tx)
        train_loss = nn.functional.cross_entropy(out, ty).item()
        train_acc = (out.argmax(1) == ty).float().mean().item()
        test_acc = (net(vx).argmax(1) == vy).float().mean().item()
    return train_loss, train_acc, test_acc


def main():
    tx, ty, vx, vy = digits.load()
    tx, ty = tx[:N_TRAIN], ty[:N_TRAIN]
    tx, ty, vx, vy = (torch.from_numpy(a).to(DEVICE) for a in (tx, ty, vx, vy))
    print(f"torch {torch.__version__} on {DEVICE}; width {WIDTH}, {N_TRAIN} training "
          f"pictures, {EPOCHS} epochs, batch {BATCH}, SGD lr {LR} momentum 0.9, "
          f"seeds {SEEDS}")
    print("train loss is measured on all the training pictures after the last epoch")
    print()
    print(f"{'arm':<9}{'depth':>6}{'train loss: mean':>18}{'low':>9}{'high':>9}"
          f"{'train acc':>11}{'test acc':>10}")
    table = {}
    for arm in ARMS:
        for depth in DEPTHS:
            started = time.time()
            rows = [run(depth, arm, s, tx, ty, vx, vy) for s in SEEDS]
            losses = [r[0] for r in rows]
            nan = sum(1 for v in losses if v != v)
            table[arm, depth] = losses
            print(f"{arm:<9}{depth:>6}{np.mean(losses):>18.4f}{min(losses):>9.4f}"
                  f"{max(losses):>9.4f}{np.mean([r[1] for r in rows]):>11.4f}"
                  f"{np.mean([r[2] for r in rows]):>10.4f}"
                  + (f"   {nan} of {len(SEEDS)} runs gave nan" if nan else ""))
            print(f"  ({arm} depth {depth}: {time.time() - started:.0f} s)", file=sys.stderr)
        print()
    # The verdict is computed, not typed: deeper is "worse" only when the BEST deep run
    # is still above the WORST shallow run, i.e. the gap is outside the spread.
    print("Is the deepest network worse than the shallowest, outside the spread?")
    for arm in ARMS:
        shallow, deep = table[arm, DEPTHS[0]], table[arm, DEPTHS[-1]]
        clear = min(deep) > max(shallow)
        print(f"  {arm:<9} depth {DEPTHS[0]}: {min(shallow):.4f} to {max(shallow):.4f}   "
              f"depth {DEPTHS[-1]}: {min(deep):.4f} to {max(deep):.4f}   "
              f"{'YES - every deep run is above every shallow run' if clear else 'no'}")


if __name__ == "__main__":
    main()
