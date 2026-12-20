engine = {"rpm": 4500, "temp_c": 88}
temp = engine["temp_c"]

if temp > 95:
    print("WARNING: OVERHEAT")
else:
    print(f"NORMAL: Engine at {temp} C")
