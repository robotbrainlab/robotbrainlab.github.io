"""Change one answer and fit again. Does the rule change with the examples?"""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: fit.py
import trips
from fit import search

before = search(0.01)[2][0]

# One fare typed wrongly: the 8 km trip, 19.0 entered as 29.0.
trips.TRIPS[-1] = (8, 29.0)
after = search(0.01)[2][0]

print("                      slope   height     loss")
for name, (value, slope, height) in [("the six trips", before),
                                     ("one fare typed wrong", after)]:
    print(f"{name:<20} {slope:6.2f}  {height:7.2f}  {value:7.4f}")
at_edge = after[1] in (0.0, 4.0) or after[2] in (0.0, 6.0)
print(f"the new best line is at the edge of the search: {at_edge}")
print()
print(f"result typo-slope: {after[1]}")
print(f"result typo-height: {after[2]}")
print(f"result typo-loss: {after[0]:.4f}")
