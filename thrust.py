weight = 18.5
thrust = 24.0
ratio = thrust / weight

print(f"Thrust-to-Weight Ratio: {ratio:.2f}")

if ratio > 1.0:
    print("Status: Flight Ready")
else:
    print("Status: Too Heavy")
