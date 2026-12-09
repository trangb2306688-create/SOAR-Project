
import os
import secrets


# Load administrator token from environment variable
VERIFICATION_TOKEN = os.getenv("VERIFICATION_TOKEN", "")


def verify_token(user_token):
    """
    Verify administrator authorization token.
    """

    if not user_token or not VERIFICATION_TOKEN:
        return False

    return secrets.compare_digest(
        user_token,
        VERIFICATION_TOKEN
    )


if __name__ == "__main__":
    print("=== SOAR Approval Gate ===")

    test_token = os.getenv("VERIFICATION_TOKEN", "")

    if verify_token(test_token):
        print("Approval: GRANTED")
        print("Administrator verification successful.")
    else:
        print("Approval: DENIED")
