"""The key to the hand exercise: a line with no starting charge."""
# lab-depends: trips.py
# lab-depends: loss.py
from loss import loss, show

show("Line C", 3, 0)
print(f"result loss-C: {loss(3, 0):.4f}")
