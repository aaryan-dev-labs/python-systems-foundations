raw = "  THRUST:240  "
clean = raw.strip()
parts = clean.split(":")

print(f"Sensor: {parts[0]} | Value: {parts[1]}")
