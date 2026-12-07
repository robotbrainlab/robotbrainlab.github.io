"""Trial 2 (TOC chapter 14): does a LARGER model do better on pictures it never saw?

One hidden layer. Only its width changes. The training set is made small (4,000
pictures) so that every wide model can fit it exactly, and each model is trained until
it nearly has. Two arms, because a reviewer warned the effect "usually needs some labels
made wrong on purpose before it shows on digits":

    clean      the labels as published
    noisy      15 in 100 training labels replaced by a wrong digit, chosen with a seed

The test pictures always keep their true labels. Every cell is three seeds, with the
spread printed, so a difference can be read against the noise (GATES.md section 3.2).

    MNIST_DIR=... uv run --project ../../labs python width.py > width.out
"""
import sys, time
import numpy as np
import torch
import torch.nn as nn

import digits

DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"
N_TRAIN, EPOCHS, BATCH, LR, NOISE = 4000, 300, 200, 1e-3, 0.15
WIDTHS = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096]
SEEDS = [0, 1, 2]


def noisy_labels(y, seed):
    """Replace NOISE of the labels with a different digit. Returns labels and the count."""
    rng = np.random.default_rng(seed)
    y = y.copy()
    pick = rng.choice(len(y), size=int(NOISE * len(y)), replace=False)
    y[pick] = (y[pick] + rng.integers(1, 10, size=len(pick))) % 10    # never the true one
    return y, len(pick)


def run(width, seed, tx, ty, vx, vy):
    torch.manual_seed(seed)
    net = nn.Sequential(nn.Linear(784, width), nn.ReLU(), nn.Linear(width, 10)).to(DEVICE)
    opt = torch.optim.Adam(net.parameters(), lr=LR)
    order = torch.Generator().manual_seed(seed)
    for _ in range(EPOCHS):
        perm = torch.randperm(N_TRAIN, generator=order).to(DEVICE)
        for i in range(0, N_TRAIN, BATCH):
            idx = perm[i:i + BATCH]
            loss = nn.functional.cross_entropy(net(tx[idx]), ty[idx])
            opt.zero_grad()
            loss.backward()
            opt.step()
    with torch.no_grad():
        train_err = (net(tx).argmax(1) != ty).float().mean().item()
        test_err = (net(vx).argmax(1) != vy).float().mean().item()
    return train_err, test_err


def main():
    tx, ty, vx, vy = digits.load()
    tx, ty = tx[:N_TRAIN], ty[:N_TRAIN]
    print(f"torch {torch.__version__} on {DEVICE}; {N_TRAIN} training pictures, "
          f"{EPOCHS} epochs, batch {BATCH}, Adam lr {LR}, seeds {SEEDS}")
    print("error is the share of pictures classified wrongly; test error uses true labels")
    vxd, vyd = torch.from_numpy(vx).to(DEVICE), torch.from_numpy(vy).to(DEVICE)
    txd = torch.from_numpy(tx).to(DEVICE)
    best = {}
    for arm in ["clean", "noisy"]:
        print()
        if arm == "noisy":
            _, k = noisy_labels(ty, 0)
            print(f"noisy: {k} of {N_TRAIN} training labels made wrong")
        print(f"{'arm':<7}{'width':>6}{'parameters':>12}{'train error':>13}"
              f"{'test error: mean':>18}{'low':>8}{'high':>8}")
        table = {}
        for width in WIDTHS:
            started = time.time()
            rows = []
            for s in SEEDS:
                labels = noisy_labels(ty, s)[0] if arm == "noisy" else ty
                rows.append(run(width, s, txd, torch.from_numpy(labels).to(DEVICE), vxd, vyd))
            tests = [r[1] for r in rows]
            table[width] = tests
            params = 784 * width + width + width * 10 + 10
            print(f"{arm:<7}{width:>6}{params:>12,}{np.mean([r[0] for r in rows]):>13.4f}"
                  f"{np.mean(tests):>18.4f}{min(tests):>8.4f}{max(tests):>8.4f}")
            print(f"  ({arm} width {width}: {time.time() - started:.0f} s)", file=sys.stderr)
        best[arm] = table
    # Computed verdicts. "Better" means outside the spread: the worst run of the larger
    # model is still below the best run of the smaller one.
    print()
    print("Is the largest model better on new pictures than a mid-sized one, outside the spread?")
    for arm, table in best.items():
        for small in (32, 64, 256):
            a, b = table[small], table[WIDTHS[-1]]
            clear = max(b) < min(a)
            print(f"  {arm:<6} width {small:>4}: {min(a):.4f} to {max(a):.4f}   "
                  f"width {WIDTHS[-1]}: {min(b):.4f} to {max(b):.4f}   "
                  f"{'YES' if clear else 'no'}")
    print()
    print("Does test error rise and then fall again as width grows (a second descent)?")
    for arm, table in best.items():
        means = [float(np.mean(table[w])) for w in WIDTHS]
        bumps = [(WIDTHS[i], means[i]) for i in range(1, len(WIDTHS) - 1)
                 if means[i] > means[i - 1] and means[i] > means[i + 1]]
        if bumps:
            w, m = max(bumps, key=lambda t: t[1])
            lo_before = min(means[:WIDTHS.index(w)])
            after = min(means[WIDTHS.index(w):])
            print(f"  {arm:<6} a peak of {m:.4f} at width {w}; lowest before it "
                  f"{lo_before:.4f}; lowest after it {after:.4f}")
        else:
            print(f"  {arm:<6} no interior peak: the mean test error never rises and falls again")


if __name__ == "__main__":
    main()
