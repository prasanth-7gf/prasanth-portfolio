from decimal import Decimal

total = 1000
good = 992
target = Decimal("0.995")
measured = Decimal(good) / total
allowed_bad = total * (1 - target)
actual_bad = total - good
print(f"Success: {measured:.2%}")
print(f"Target: {target:.2%}")
print(f"Allowed bad orders: {allowed_bad:.0f}")
print(f"Bad orders observed: {actual_bad}")
print("Target met" if measured >= target else "Target missed")
