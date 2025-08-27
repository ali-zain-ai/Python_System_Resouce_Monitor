import psutil
import tkinter as tk
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import time
import threading

# Data storage
cpu_usage = []
ram_usage = []
time_points = []

def update_data():
    """Continuously update CPU & RAM usage"""
    start_time = time.time()
    while True:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent

        elapsed_time = round(time.time() - start_time, 1)

        cpu_usage.append(cpu)
        ram_usage.append(ram)
        time_points.append(elapsed_time)

        # Keep only last 30 points
        if len(cpu_usage) > 30:
            cpu_usage.pop(0)
            ram_usage.pop(0)
            time_points.pop(0)

        update_graph()
        update_labels(cpu, ram)

def update_graph():
    """Redraw the graphs with new data"""
    ax1.clear()
    ax2.clear()

    ax1.plot(time_points, cpu_usage, color="blue", marker="o")
    ax1.set_title("CPU Usage (%)")
    ax1.set_ylim(0, 100)
    ax2.plot(time_points, ram_usage, color="green", marker="o")
    ax2.set_title("RAM Usage (%)")
    ax2.set_ylim(0, 100)

    canvas.draw()

def update_labels(cpu, ram):
    """Update text labels for instant values"""
    cpu_label.config(text=f"CPU: {cpu}%")
    ram_label.config(text=f"RAM: {ram}%")

# GUI Setup
root = tk.Tk()
root.title("📊 System Resource Monitor")
root.geometry("700x600")

title = tk.Label(root, text="System Resource Monitor", font=("Arial", 16, "bold"))
title.pack(pady=10)

cpu_label = tk.Label(root, text="CPU: --%", font=("Arial", 14))
cpu_label.pack()

ram_label = tk.Label(root, text="RAM: --%", font=("Arial", 14))
ram_label.pack()

# Matplotlib Figure
fig = Figure(figsize=(6, 4), dpi=100)
ax1 = fig.add_subplot(211)
ax2 = fig.add_subplot(212)

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(pady=20)

# Run data update in background thread
thread = threading.Thread(target=update_data, daemon=True)
thread.start()

root.mainloop()
