import tkinter as tk
from tkinter import ttk

import requests

API_URL = "http://127.0.0.1:8000/api/status/"

root = tk.Tk()
root.title("SnapStudio Remote Command Center")
root.geometry("420x330")
root.resizable(False, False)

ttk.Label(root, text="SnapStudio Remote Command Center",
          font=("Segoe UI", 14, "bold")).pack(pady=(15, 5))

connection_label = ttk.Label(root, text="Not connected", font=("Segoe UI", 10))
connection_label.pack(pady=(0, 10))

frame = ttk.Frame(root)
frame.pack(padx=20, pady=5, fill="x")

fields = [
    ("Server status:", "status"),
    ("Studio:", "studio"),
    ("Server time:", "server_time"),
    ("Appointments today:", "appointments_today"),
    ("Pending requests:", "pending_requests"),
    ("Photographers on duty:", "photographers_on_duty"),
]

value_labels = {}
for row, (caption, key) in enumerate(fields):
    ttk.Label(frame, text=caption, font=("Segoe UI", 10)).grid(
        row=row, column=0, sticky="w", pady=3)
    value = ttk.Label(frame, text="--", font=("Segoe UI", 10, "bold"))
    value.grid(row=row, column=1, sticky="w", padx=15, pady=3)
    value_labels[key] = value


def clear_values():
    for label in value_labels.values():
        label.config(text="--")


def refresh():
    try:
        response = requests.get(API_URL, timeout=5)
        if response.status_code == 200:
            data = response.json()
            for key, label in value_labels.items():
                label.config(text=str(data[key]))
            connection_label.config(text="Connected", foreground="green")
        else:
            clear_values()
            connection_label.config(
                text=f"Server error: HTTP {response.status_code}",
                foreground="red")
    except requests.exceptions.ConnectionError:
        clear_values()
        connection_label.config(text="Server unreachable", foreground="red")
    except requests.exceptions.Timeout:
        clear_values()
        connection_label.config(text="Request timed out", foreground="red")
    except (ValueError, KeyError):
        clear_values()
        connection_label.config(text="Unexpected response format",
                                foreground="red")


ttk.Button(root, text="Refresh", command=refresh).pack(pady=15)

refresh()
root.mainloop()
