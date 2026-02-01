import os
import json
from datetime import datetime

FILES_FOLDER = "files"
CONFIG_FILE = "config.json"
LOG_FILE = "log.txt"

def load_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def log_action(message):
    with open(LOG_FILE, "a") as log:
        log.write(f"[{datetime.now()}] {message}\n")

def rename_files():
    if not os.path.exists(FILES_FOLDER):
        os.makedirs(FILES_FOLDER)
        print("Folder 'files' created. Add files and run again.")
        return

    config = load_config()
    base_name = config.get("base_name", "file")
    counter = config.get("start_number", 1)

    files = os.listdir(FILES_FOLDER)

    for filename in files:
        old_path = os.path.join(FILES_FOLDER, filename)

        if not os.path.isfile(old_path):
            continue

        name, extension = os.path.splitext(filename)
        new_name = f"{base_name}_{counter}{extension}"
        new_path = os.path.join(FILES_FOLDER, new_name)

        if not os.path.exists(new_path):
            os.rename(old_path, new_path)
            log_action(f"Renamed {filename} -> {new_name}")
            counter += 1

    print("Files renamed successfully.")

if __name__ == "__main__":
    rename_files()
