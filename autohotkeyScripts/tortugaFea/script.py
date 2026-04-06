import time
import re

file_path = "/home/teromax34/Documents/codigos/autohotkeyScripts/tortugaFea/codigos.txt"

# Read the file once
with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in lines:
    line = line.rstrip("\n")

    # Skip empty lines
    if not line.strip():
        continue

    # Sleep command detection
    match = re.match(r"sleep\s+(\d+(\.\d+)?)", line, re.IGNORECASE)
    if match:
        duration = float(match.group(1))
        time.sleep(duration)
    else:
        keyboard.send_keys(line)
        keyboard.send_keys("<enter>")
        time.sleep(1)