# keyboard_hook.py
import logging
from collections import deque
from pynput import keyboard

log = logging.getLogger("keyboard")
kbd_buffer = deque(maxlen=10_000)   # simple ring‑buffer

def on_press(key):
    try:
        kbd_buffer.append({
            "key": key.char,
            "time": key.timestamp if hasattr(key, "timestamp") else None
        })
    except AttributeError:  # special keys (Ctrl, Alt, etc.)
        kbd_buffer.append({"key": str(key), "time": None})

def start_hook():
    log.info("Starting keyboard hook")
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()   # blocks until the program exits
