import hashlib
import json
import os
import sys

MONITOR_DIR = os.path.expanduser("~/fim_test")
BASELINE_FILE = "baseline.json"

def hash_file(filepath):
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()

def scan_directory(directory):
    hashes = {}
    for root, _, files in os.walk(directory):
        for name in files:
            path = os.path.join(root, name)
            hashes[path] = hash_file(path)
    return hashes

def create_baseline():
    hashes = scan_directory(MONITOR_DIR)
    with open(BASELINE_FILE, "w") as f:
        json.dump(hashes, f, indent=4)
    print(f"[+] Baseline saved for {len(hashes)} file(s) in {MONITOR_DIR}.")

def check_integrity():
    if not os.path.exists(BASELINE_FILE):
        print("[-] No baseline found. Run: python3 fim.py baseline")
        return

    with open(BASELINE_FILE, "r") as f:
        baseline = json.load(f)

    current = scan_directory(MONITOR_DIR)
    changes = False

    for path, current_hash in current.items():
        if path not in baseline:
            print(f"[!] NEW FILE ADDED: {path}")
            changes = True
        elif baseline[path] != current_hash:
            print(f"[!] FILE MODIFIED: {path}")
            changes = True

    for path in baseline:
        if path not in current:
            print(f"[!] FILE DELETED: {path}")
            changes = True

    if not changes:
        print("[+] All files intact. No changes detected.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 fim.py [baseline|check]")
    elif sys.argv[1] == "baseline":
        create_baseline()
    elif sys.argv[1] == "check":
        check_integrity()
