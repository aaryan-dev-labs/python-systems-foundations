for rpm in range(1000, 6000, 1000):
    thrust = rpm * 0.005
    print(f"RPM: {rpm} -> Estimated Thrust: {thrust:.1f} kg")
