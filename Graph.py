import matplotlib.pyplot as plt
import time
import os

file_path = "water_level.txt"

plt.ion()  # Turn on interactive mode
fig, ax = plt.subplots()
x_data, y_data = [], []
line, = ax.plot(x_data, y_data, '-b')

while True:
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            lines = f.readlines()

        # Parse all values
        y_data = [float(x.strip()) for x in lines if x.strip()]
        x_data = list(range(len(y_data)))

        # Update graph
        line.set_xdata(x_data)
        line.set_ydata(y_data)
        ax.relim()
        ax.autoscale_view()
        plt.xlabel("Time")
        plt.ylabel("Water Level (m)")
        plt.title("Live Water Level Monitoring")
        plt.draw()
        plt.pause(1)  # Update every second
    else:
        print("Waiting for file...")
        time.sleep(1)
