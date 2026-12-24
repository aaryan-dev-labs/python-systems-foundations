rpm = 5500
with open("flight.log", "a") as f:
    f.write(f"Engine Log: {rpm} RPM\n")

print("Saved to flight.log")
