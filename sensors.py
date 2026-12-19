readings = [18.2, 21.5, 24.0, 26.8]
readings.append(29.1)

print(f"First reading: {readings[0]}")
print(f"Total samples: {len(readings)}")

for r in readings:
    print(f"Logged Thrust: {r} kg")
