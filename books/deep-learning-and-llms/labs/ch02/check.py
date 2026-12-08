"""The key to the hand exercise: one update from w = 3."""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: slope.py
from loss import predict
from slope import HEIGHT, bowl, formula
from trips import TRIPS

w, rate = 3, 0.01
print(f"at w = {w}, with the height held at {HEIGHT}:")
print("    km    fare   error   2 x error x km")
for km, fare in TRIPS:
    error = predict(w, HEIGHT, km) - fare
    print(f"  {km:4d}  {fare:6.1f}  {error:+6.2f}  {2 * error * km:15.2f}")
print(f"  added up:           {formula(w) * len(TRIPS):15.2f}")
print(f"  divided by {len(TRIPS)} trips:  {formula(w):15.4f}")
new = w - rate * formula(w)
print(f"one update: {w} - {rate} x {formula(w):.4f} = {new:.4f}")
print(f"the loss before: {bowl(w):.4f}   the loss after: {bowl(new):.4f}")
print()
print(f"result slope-at-3: {formula(w):.4f}")
print(f"result after-one-update: {new:.4f}")
