import csv
import os
import time
from datetime import datetime

# Current log file
LOG_FILE = None

# Prevent duplicate logs
last_logged = {}

# Cooldown in seconds
COOLDOWN = 3


def set_log_file(file_path):
    """
    Set the log file for the current exam.
    """
    global LOG_FILE
    LOG_FILE = file_path

    folder = os.path.dirname(LOG_FILE)
    os.makedirs(folder, exist_ok=True)

    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Time", "Violation"])


def log_violation(violation):
    """
    Log a violation with cooldown.
    """

    global LOG_FILE

    if LOG_FILE is None:
        return

    current_time = time.time()

    # Prevent repeated logging
    if violation in last_logged:
        if current_time - last_logged[violation] < COOLDOWN:
            return

    last_logged[violation] = current_time

    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            violation
        ])

    print(f"[LOGGED] {violation}")