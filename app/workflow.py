
import os

from app.detection.detector import detect_ssh_brute_force
from app.playbooks.engine import execute_playbook


from app.database.db import initialize_database


def run_soar_workflow():
    print("=" * 45)
    print("       SOAR AUTOMATED RESPONSE WORKFLOW")
    print("=" * 45)

    # Initialize database
    initialize_database()

    # Step 1: Detect threats
    log_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "logs",
        "auth.log"
    )

    alerts = detect_ssh_brute_force(log_path)

    if not alerts:
        print("\nNo threats detected.")
        return

    for alert in alerts:
        print("\n[1] THREAT DETECTED")
        print(f"Source IP: {alert['source_ip']}")
        print(f"Event: {alert['event_type']}")
        print(f"Severity: {alert['severity']}")

        print("Threat alert saved to database.")

        # Step 2: Execute playbook
        playbook = execute_playbook(alert)

        if not playbook:
            print("\nNo matching playbook.")
            continue

        print("\n[2] PLAYBOOK SELECTED")
        print(f"Playbook: {playbook['name']}")

        # Step 3: Administrator approval
        print("\n[3] ADMINISTRATOR APPROVAL")
        print("Approval: PENDING")
        print("Please review this alert in the SOAR Dashboard.")

        # Step 4: Response action
        print("\n[4] RESPONSE ACTION")
        print("Waiting for administrator approval.")

        # Step 5: Workflow result
        print("\n[5] WORKFLOW RESULT")
        print("Status: WAITING FOR APPROVAL")

        print("-" * 45)


if __name__ == "__main__":
    run_soar_workflow()
