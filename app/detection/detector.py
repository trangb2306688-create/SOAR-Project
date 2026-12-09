
import re
import os
import hashlib
from collections import defaultdict

from app.database.db import (
    is_log_processed,
    save_processed_log,
    save_alert
)


FAILED_LOGIN_THRESHOLD = 5


def calculate_file_hash(log_file):
    sha256 = hashlib.sha256()

    with open(log_file, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def detect_ssh_brute_force(log_file):

    file_hash = calculate_file_hash(log_file)

    if is_log_processed(file_hash):
        print("Log file has already been processed.")
        return []

    failed_attempts = defaultdict(int)

    pattern = re.compile(
        r"Failed password for .* from (\d{1,3}(?:\.\d{1,3}){3})"
    )

    with open(log_file, "r", encoding="utf-8") as file:
        for line in file:
            match = pattern.search(line)

            if match:
                ip_address = match.group(1)
                failed_attempts[ip_address] += 1

    alerts = []

    for ip_address, count in failed_attempts.items():
        if count >= FAILED_LOGIN_THRESHOLD:
            alert = {
                "source_ip": ip_address,
                "event_type": "SSH Brute Force",
                "failed_attempts": count,
                "severity": "High",
                "status": "New"
            }

            alerts.append(alert)
            save_alert(alert)

    save_processed_log(file_hash, os.path.abspath(log_file))

    return alerts


if __name__ == "__main__":
    log_path = os.path.join(
        os.path.dirname(__file__),
        "..", "..", "logs", "auth.log"
    )

    alerts = detect_ssh_brute_force(log_path)

    print("=== SOAR Threat Detection ===")

    if alerts:
        for alert in alerts:
            print(f"Source IP: {alert['source_ip']}")
            print(f"Event Type: {alert['event_type']}")
            print(f"Failed Attempts: {alert['failed_attempts']}")
            print(f"Severity: {alert['severity']}")
            print(f"Status: {alert['status']}")
            print("-" * 35)
    else:
        print("No new threats detected.")
