raw = "ERR"

try:
    rpm = int(raw)
    print(f"Valid RPM: {rpm}")
except:
    print("Sensor glitch ignored - keeping system alive")
