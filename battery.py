volts = 12.6

while volts > 10.5:
    print(f"Battery: {volts:.1f} V")
    volts = volts - 0.5
    if volts < 11.0:
        print("LOW BATTERY CUTOFF")
        break
