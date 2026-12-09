
from datetime import datetime


# Simulated blocked IP addresses
blocked_ips = []


def block_ip(ip_address):
    """
    Simulate blocking an IP address.
    No real firewall rules are changed.
    """

    if ip_address in blocked_ips:
        return {
            "success": False,
            "message": f"IP {ip_address} is already blocked."
        }

    blocked_ips.append(ip_address)

    return {
        "success": True,
        "message": f"IP {ip_address} blocked successfully.",
        "ip_address": ip_address,
        "action": "Simulated IP Blocking",
        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }


if __name__ == "__main__":
    print("=== SOAR Response Module ===")

    result = block_ip("192.168.1.50")

    print(result["message"])

    if result["success"]:
        print(f"Action: {result['action']}")
        print(f"Timestamp: {result['timestamp']}")

    print("\nBlocked IP List:")
    for ip in blocked_ips:
        print(f"- {ip}")
