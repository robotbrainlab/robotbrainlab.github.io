"""How wrong is one straight line? Print each error, and then the loss."""
# lab-depends: trips.py
from trips import TRIPS


def predict(slope, height, km):
    """The model: a straight line. Two parameters, one input."""
    return slope * km + height


def loss(slope, height):
    """Mean squared error: square each error, then take the mean."""
    total = 0.0
    for km, fare in TRIPS:
        error = predict(slope, height, km) - fare
        total += error ** 2
    return total / len(TRIPS)


def show(name, slope, height):
    print(f"{name}: fare = {slope} x km + {height}")
    print("    km    fare   predicted   error   squared")
    sum_errors, sum_squares = 0.0, 0.0
    for km, fare in TRIPS:
        predicted = predict(slope, height, km)
        error = predicted - fare
        sum_errors += error
        sum_squares += error ** 2
        print(f"  {km:4d}  {fare:6.1f}  {predicted:10.1f}"
              f"  {error:+6.1f}  {error ** 2:8.2f}")
    print(f"  errors added up:          {sum_errors:+.2f}")
    print(f"  squared errors added up:  {sum_squares:.2f}")
    print(f"  divided by {len(TRIPS)} trips:       {loss(slope, height):.4f}")
    print()


if __name__ == "__main__":
    show("Line A", 0, 11)
    show("Line B", 2, 3)
    print(f"result loss-A: {loss(0, 11):.4f}")
    print(f"result loss-B: {loss(2, 3):.4f}")
    print(f"result times-smaller: {loss(0, 11) / loss(2, 3):.0f}")
