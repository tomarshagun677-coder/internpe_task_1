import tkinter as tk
from datetime import datetime

# Window
root = tk.Tk()
root.title("Digital Clock")
root.geometry("700x430")
root.configure(bg="#0b1020")

# Title
title = tk.Label(
    root,
    text="PYTHON DIGITAL CLOCK",
    font=("Arial", 22, "bold"),
    fg="#55e6ff",
    bg="#0b1020"
)
title.pack(pady=(30, 5))

subtitle = tk.Label(
    root,
    text="Real-time clock using Python + Tkinter",
    font=("Arial", 11),
    fg="#8ea4c7",
    bg="#0b1020"
)
subtitle.pack()

# Clock frame
clock_frame = tk.Frame(
    root,
    bg="#111a2e",
    highlightthickness=1,
    highlightbackground="#20304f"
)
clock_frame.pack(fill="both", expand=True, padx=40, pady=25)

# Time
time_label = tk.Label(
    clock_frame,
    text="00:00:00",
    font=("Consolas", 60, "bold"),
    fg="#eaf2ff",
    bg="#111a2e"
)
time_label.pack(pady=(55, 5))

# Date
date_label = tk.Label(
    clock_frame,
    text="",
    font=("Arial", 18, "bold"),
    fg="#55e6ff",
    bg="#111a2e"
)
date_label.pack()

# Status
status_label = tk.Label(
    clock_frame,
    text="● LIVE",
    font=("Arial", 11, "bold"),
    fg="#70ff9b",
    bg="#111a2e"
)
status_label.pack(pady=25)


# Function to update clock
def update_clock():
    current_time = datetime.now()

    time_label.config(
        text=current_time.strftime("%I:%M:%S %p")
    )

    date_label.config(
        text=current_time.strftime("%A, %d %B %Y")
    )

    # Update every 1 second
    root.after(1000, update_clock)


# Start clock
update_clock()

# Run application
root.mainloop()