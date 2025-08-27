📊 System Resource Monitor (Python + Tkinter + Matplotlib)

A real-time system monitoring tool built in Python that shows live CPU & RAM usage with interactive graphs.
It uses psutil for system stats, matplotlib for plotting, and Tkinter for the graphical interface.

✨ Features

🔄 Live CPU & RAM usage monitoring

📈 Dynamic line graphs with real-time updates

🖥️ Tkinter GUI with easy-to-use interface

⚡ Lightweight (uses only standard + popular Python libraries)

🔍 Keeps track of the last 30 seconds of data

🖼️ Preview

When you run the program, you’ll see:

CPU usage (%) with a live updating graph

RAM usage (%) with a live updating graph

Instant CPU and RAM values displayed as labels

🛠️ Installation

Clone the repository or download the script.

git clone https://github.com/your-username/system-resource-monitor.git
cd system-resource-monitor


Install dependencies
Make sure you have Python 3 installed. Then run:

pip install psutil matplotlib


Run the program

python monitor.py

📚 Requirements

Python 3.7+

Libraries:

psutil → for CPU/RAM usage

matplotlib → for graph plotting

tkinter → for GUI (comes preinstalled with Python on most systems)

🚀 How It Works

A background thread fetches CPU & RAM usage every second using psutil.

Data points are stored in lists, keeping only the latest 30 points.

matplotlib updates the line graphs dynamically.

CPU & RAM labels show the latest values in real time.

⚠️ Known Issues

❌ In the code, the labels use CPU and RAM instead of cpu and ram (case-sensitive).
To fix this, update the update_labels function:

def update_labels(cpu, ram):
    cpu_label.config(text=f"CPU: {cpu}%")
    ram_label.config(text=f"RAM: {ram}%")


Graph refresh may appear slightly delayed because of psutil.cpu_percent(interval=1).

🔮 Future Improvements

Add disk and network usage graphs

Export monitoring logs to CSV

Dark mode UI for better visuals

Option to change refresh rate

👨‍💻 Author

Created by Ali Zain (@MindFuelByAli)
📌 Follow for more Python projects & tutorials

📜 License

This project is open-source under the MIT License.
Feel free to use, modify, and share!
