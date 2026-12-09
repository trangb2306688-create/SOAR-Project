
def execute_playbook(alert):
    """
    Execute a response playbook based on a threat alert.
    """

    if alert["event_type"] == "SSH Brute Force":
        playbook = {
            "name": "SSH Brute Force Response",
            "trigger": "SSH Brute Force",
            "actions": [
                "Create security incident",
                "Request administrator approval",
                "Simulate IP blocking",
                "Record response in audit log"
            ]
        }

        return playbook

    return None


if __name__ == "__main__":
    sample_alert = {
        "source_ip": "192.168.1.50",
        "event_type": "SSH Brute Force",
        "failed_attempts": 5,
        "severity": "High",
        "status": "New"
    }

    result = execute_playbook(sample_alert)

    print("=== SOAR Playbook Engine ===")

    if result:
        print(f"Playbook: {result['name']}")
        print(f"Trigger: {result['trigger']}")
        print("Response Actions:")

        for index, action in enumerate(result["actions"], start=1):
            print(f"{index}. {action}")
    else:
        print("No matching playbook found.")
