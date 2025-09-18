import hashlib
import os
import json
import datetime

def generate_hash(file_path):
    sha256=hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception as e:
        return None
    

def detect_changes(directory):
    with open("hash_db.json", "r") as f:
        baseline = json.load(f)
    alerts = []
    for path, old_hash in baseline.items():
        new_hash = generate_hash(path)
        if new_hash and new_hash != old_hash:
            alerts.append(f"[ALERT] {path} changed!")
        if alerts:
            with open("fim_alerts.log", "a") as log_file:
                log_file.write(str(datetime.datetime.now())  +  "\n")
                for alert in alerts:
                    print(alert)
                    log_file.write( alert +  "\n")
                log_file.write("\n")
        else:
            print("[+] No changes detected.")

if __name__ == "__main__":
    monitored_dir = "/etc"
    detect_changes(monitored_dir)
