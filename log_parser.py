import re
from collections import Counter

log_file = "/var/log/auth.log"
threshold = 3  # Flag any IP with 3 or more failed attempts

failed_ips = []
ip_pattern = re.compile(r"from (\d+\.\d+\.\d+\.\d+)")

try:
    with open(log_file, "r") as f:
        for line in f:
            if "Failed password" in line or "Invalid user" in line:
                match = ip_pattern.search(line)
                if match:
                    failed_ips.append(match.group(1))

    counts = Counter(failed_ips)

    print("=== SSH Failed Login Summary ===")
    if not counts:
        print("No failed SSH logins found.")
    else:
        for ip, count in counts.most_common():
            alert = " [!] POTENTIAL BRUTE FORCE" if count >= threshold else ""
            print(f"IP: {ip} | Failed attempts: {count}{alert}")

except PermissionError:
    print("Permission denied. Run this script with sudo.")
except FileNotFoundError:
    print(f"Could not find {log_file}.")
