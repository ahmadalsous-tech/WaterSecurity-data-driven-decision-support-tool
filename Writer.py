import time
import random

# File that will store water level readings
file_path = "water_level.txt"

# Clear the file at the start (optional)
with open(file_path, "w") as f:
    f.write("")

# Generate and write 100 readings, one every second
for i in range(100):
    level = round(random.uniform(0.0, 5.0), 2)  # random water level (0.00 - 5.00 meters)

    # Append the new reading to the file
    with open(file_path, "a") as f:
        f.write(f"{level}\n")

    print(f"Recorded water level: {level} m")  # optional: show progress in console
    time.sleep(1)  # wait 1 second before the next reading
