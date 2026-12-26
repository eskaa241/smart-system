import tkinter as tk
from tkinter import ttk
from datetime import datetime
import random

class SmartSystemDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart System Dashboard")
        self.root.geometry("1100x650")
        self.root.configure(bg="#eeeeee")

        # System variables
        self.away_mode = False
        self.alarm_active = False

        # Sensor values - dummy data
        self.sound_level = 35
        self.window_open = False
        self.movement_detected = False
        self.previous_sound_warning = False

        self.create_dashboard()
        self.update_sensors()

    # Creates the dashboard window
    def create_dashboard(self):
        header = tk.Frame(self.root, bg="#1F2937", height=70)
        header.pack(fill="x")

        tk.Label(header, text="SMART SYSTEM DASHBOARD",
                 font=("Arial", 20, "bold"),
                 bg="#1F2937", fg="white").pack(pady=20)

        main_frame = tk.Frame(self.root, bg="#eeeeee")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        left_frame = tk.Frame(main_frame, bg="#eeeeee")
        left_frame.pack(side="left", fill="both", expand=True, padx=(0, 15))

        right_frame = tk.Frame(main_frame, bg="#eeeeee", width=400)
        right_frame.pack(side="right", fill="both", expand=True)

        # Shows if the system is secure or an alarm is active
        self.status_label = tk.Label(
            left_frame, text="SYSTEM SECURE",
            font=("Arial", 16, "bold"),
            bg="#16A34A", fg="white", pady=12
        )
        self.status_label.pack(fill="x", pady=(0, 20))

        # Displays sensor information
        sensor_frame = tk.Frame(left_frame, bg="#eeeeee")
        sensor_frame.pack(fill="x", pady=10)

        self.sound_label = self.create_sensor(sensor_frame, "Sound Level", "35", 0)
        self.window_label = self.create_sensor(sensor_frame, "Window Sensor", "Closed", 1)
        self.movement_label = self.create_sensor(sensor_frame, "Movement", "None", 2)

        # Notifications section
        tk.Label(left_frame, text="Notifications",
                 font=("Arial", 16, "bold"),
                 bg="#eeeeee", fg="#1F2937").pack(anchor="w", pady=(20, 10))

        table_frame = tk.Frame(left_frame)
        table_frame.pack(fill="both", expand=True)

        self.notification_table = ttk.Treeview(
            table_frame, columns=("Time", "Event"),
            show="headings", height=8
        )

        self.notification_table.heading("Time", text="Time")
        self.notification_table.heading("Event", text="Event")
        self.notification_table.column("Time", width=100)
        self.notification_table.column("Event", width=300)
        self.notification_table.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            table_frame, orient="vertical",
            command=self.notification_table.yview
        )
        scrollbar.pack(side="right", fill="y")
        self.notification_table.configure(yscrollcommand=scrollbar.set)

        # Dashboard buttons
        button_frame = tk.Frame(left_frame, bg="#eeeeee")
        button_frame.pack(fill="x", pady=15)

        tk.Button(button_frame, text="Reset Alarm",
                  command=self.reset_alarm,
                  bg="#DC2626", fg="white",
                  font=("Arial", 10, "bold")).pack(side="left", padx=5)

        self.mode_button = tk.Button(
            button_frame, text="Enable Away Mode",
            command=self.toggle_away_mode,
            bg="#2563EB", fg="white",
            font=("Arial", 10, "bold")
        )
        self.mode_button.pack(side="left", padx=5)

        tk.Button(button_frame, text="Clear Notifications",
                  command=self.clear_notifications,
                  bg="#4B5563", fg="white",
                  font=("Arial", 10, "bold")).pack(side="left", padx=5)

        # Sensor graph area
        graph_frame = tk.Frame(
            right_frame, bg="white",
            highlightbackground="#D1D5DB",
            highlightthickness=1
        )
        graph_frame.pack(fill="both", expand=True)

        tk.Label(graph_frame, text="Sensor Data Visualisation",
                 font=("Arial", 16, "bold"),
                 bg="white", fg="#374151").pack(pady=15)

        tk.Label(graph_frame,
                 text="Sensor data will be displayed here",
                 font=("Arial", 11),
                 bg="white", fg="#374151").pack(pady=20)

    # Creates a card for each sensor
    def create_sensor(self, parent, title, value, column):
        card = tk.Frame(
            parent, bg="white", padx=15, pady=20,
            highlightbackground="#D1D5DB",
            highlightthickness=1
        )
        card.grid(row=0, column=column, padx=5, sticky="nsew")
        parent.columnconfigure(column, weight=1)

        tk.Label(card, text=title,
                 font=("Arial", 11, "bold"),
                 bg="white", fg="#374151").pack()

        value_label = tk.Label(
            card, text=value,
            font=("Arial", 15, "bold"),
            bg="white", fg="#16A34A"
        )
        value_label.pack(pady=10)

        return value_label

    # Generates random sensor values
    def simulate_sensor_data(self):
        self.sound_level = random.randint(20, 80)
        self.window_open = random.choice([True, False])
        self.movement_detected = random.choice([True, False])

    # Updates the values shown on the dashboard
    def update_sensor_display(self):
        self.sound_label.config(
            text=f"{self.sound_level} dB",
            fg="red" if self.sound_level > 65 else "green"
        )

        self.window_label.config(
            text="Open" if self.window_open else "Closed",
            fg="red" if self.window_open else "green"
        )

        self.movement_label.config(
            text="Detected" if self.movement_detected else "None",
            fg="red" if self.movement_detected else "green"
        )

    # Checks if any sensor has triggered an alarm
    def check_alarm_conditions(self):
        if self.away_mode and self.window_open:
            self.trigger_alarm("Window opened while Away Mode is active")
        elif self.away_mode and self.movement_detected:
            self.trigger_alarm("Movement detected while Away Mode is active")

        # Adds a notification if the sound level is too high
        if self.sound_level > 65:
            if not self.previous_sound_warning:
                self.add_notification("Warning: High sound level detected")
            self.previous_sound_warning = True
        else:
            self.previous_sound_warning = False

    # Activates the alarm
    def trigger_alarm(self, reason):
        if not self.alarm_active:
            self.alarm_active = True
            self.status_label.config(text="ALARM ACTIVE", bg="#DC2626")
            self.add_notification(f"ALARM: {reason}")

    # Adds a new notification with the current time
    def add_notification(self, message):
        current_time = datetime.now().strftime("%H:%M:%S")
        self.notification_table.insert("", 0, values=(current_time, message))

    # Resets the alarm
    def reset_alarm(self):
        if self.alarm_active:
            self.alarm_active = False
            self.status_label.config(text="SYSTEM SECURE", bg="#16A34A")
            self.add_notification("Alarm has been reset")
        else:
            self.add_notification("Reset requested - no active alarm")

    # Switches between Away Mode and Home Mode
    def toggle_away_mode(self):
        self.away_mode = not self.away_mode

        if self.away_mode:
            self.mode_button.config(text="Enable Home Mode", bg="#16A34A")
            self.add_notification("Away Mode enabled")
        else:
            self.mode_button.config(text="Enable Away Mode", bg="#2563EB")
            self.add_notification("Home Mode enabled")

    # Removes all notifications from the table
    def clear_notifications(self):
        for item in self.notification_table.get_children():
            self.notification_table.delete(item)

    # 
    def update_sensors(self):
        return

if __name__ == "__main__":
    root = tk.Tk()
    app = SmartSystemDashboard(root)
    root.mainloop()