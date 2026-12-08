"""The key to the hand exercises."""
import numpy as np

u = np.array([2, 1, 0, 3])
v = np.array([1, 4, 2, 0])
print(f"u . v          = {u @ v}")
print(f"u . u          = {u @ u}")
print(f"length of u    = {np.sqrt(u @ u):.4f}")
print(f"v . v          = {v @ v}")
print(f"length of v    = {np.sqrt(v @ v):.4f}")
print(f"2 x u + v      = {2 * u + v}")
print()
P = np.array([[0, 2, 1],
              [3, 1, 0]])
Q = np.array([[1, 0],
              [2, 1],
              [0, 5]])
print(f"P has shape {P.shape}, Q has shape {Q.shape}")
print(f"P @ Q has shape {(P @ Q).shape}:")
print(P @ Q)
print(f"Q @ P has shape {(Q @ P).shape}:")
print(Q @ P)
print(f"P transposed has shape {P.T.shape}:")
print(P.T)
print()
print(f"result u-dot-v: {u @ v}")
print(f"result length-u: {np.sqrt(u @ u):.4f}")
