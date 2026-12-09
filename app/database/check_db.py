
from app.database.db import get_connection


def display_table(cursor, table_name):
    print(f"\n=== {table_name.upper()} ===")

    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()

    if not rows:
        print("No records found.")
        return

    columns = [description[0] for description in cursor.description]

    print(" | ".join(columns))
    print("-" * 80)

    for row in rows:
        print(" | ".join(str(value) for value in row))


if __name__ == "__main__":
    connection = get_connection()
    cursor = connection.cursor()

    display_table(cursor, "threat_alerts")
    display_table(cursor, "audit_logs")
    display_table(cursor, "blocked_ips")
    display_table(cursor, "processed_logs")

    connection.close()
