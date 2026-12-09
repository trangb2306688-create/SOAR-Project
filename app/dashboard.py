import os
from dotenv import load_dotenv

load_dotenv()

from flask import Flask, render_template, request, redirect, url_for, flash

from app.database.db import (
    get_connection,
    save_blocked_ip,
    save_audit_log
)

from app.approval.approval import verify_token
from app.response.responder import block_ip

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

app.secret_key = os.getenv("SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("SECRET_KEY is not configured.")

@app.route("/")
def dashboard():
    connection = get_connection()
    cursor = connection.cursor()

    # Total threat alerts
    cursor.execute("SELECT COUNT(*) FROM threat_alerts")
    total_alerts = cursor.fetchone()[0]

    # High severity alerts
    cursor.execute(
        "SELECT COUNT(*) FROM threat_alerts WHERE severity = ?",
        ("High",)
    )
    high_alerts = cursor.fetchone()[0]

    # Total blocked IPs
    cursor.execute("SELECT COUNT(*) FROM blocked_ips")
    total_blocked = cursor.fetchone()[0]

    # Total audit logs
    cursor.execute("SELECT COUNT(*) FROM audit_logs")
    total_audit = cursor.fetchone()[0]

    # Recent threat alerts
    cursor.execute("""
        SELECT source_ip, event_type, severity, status, created_at
        FROM threat_alerts
        ORDER BY id DESC
        LIMIT 10
    """)
    alerts = cursor.fetchall()

    # Blocked IP list
    cursor.execute("""
        SELECT ip_address, reason, blocked_at
        FROM blocked_ips
        ORDER BY id DESC
        LIMIT 10
    """)
    blocked_ips = cursor.fetchall()

    # Threat severity statistics
    cursor.execute("""
        SELECT severity, COUNT(*)
        FROM threat_alerts
        GROUP BY severity
    """)
    severity_data = cursor.fetchall()

    severity_labels = [row[0] for row in severity_data]
    severity_values = [row[1] for row in severity_data]

    # Audit action statistics
    cursor.execute("""
        SELECT action, COUNT(*)
        FROM audit_logs
        GROUP BY action
    """)
    action_data = cursor.fetchall()

    action_labels = [row[0] for row in action_data]
    action_values = [row[1] for row in action_data]

    connection.close()

    return render_template(
        "dashboard.html",
        total_alerts=total_alerts,
        high_alerts=high_alerts,
        total_blocked=total_blocked,
        total_audit=total_audit,
        alerts=alerts,
        blocked_ips=blocked_ips,
        severity_labels=severity_labels,
        severity_values=severity_values,
        action_labels=action_labels,
        action_values=action_values
    )


@app.route("/approve", methods=["POST"])
def approve_response():
    user_token = request.form.get("admin_token", "").strip()

    connection = get_connection()
    cursor = connection.cursor()

    # Get the latest threat alert
    cursor.execute("""
        SELECT id, source_ip, event_type
        FROM threat_alerts
        ORDER BY id DESC
        LIMIT 1
    """)
    alert = cursor.fetchone()

    connection.close()

    if not alert:
        flash("No threat alert found.", "error")
        return redirect(url_for("dashboard"))

    alert_id = alert[0]
    source_ip = alert[1]
    event_type = alert[2]

    # Verify administrator authorization
    if verify_token(user_token):

        save_audit_log(
            source_ip,
            "Administrator Approval",
            "GRANTED"
        )

        # Check whether the IP is already stored in the database
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT 1 FROM blocked_ips WHERE ip_address = ?",
            (source_ip,)
        )

        already_blocked = cursor.fetchone() is not None
        connection.close()

        if already_blocked:
            response = {
                "success": False,
                "message": f"IP {source_ip} is already blocked."
            }
        else:
            response = block_ip(source_ip)

        if response["success"]:

            save_blocked_ip(source_ip, event_type)

            save_audit_log(
                source_ip,
                "Simulated IP Blocking",
                response["message"]
            )

            flash(
                f"Approval granted. {response['message']}",
                "success"
            )

        else:
            save_audit_log(
                source_ip,
                "Simulated IP Blocking",
                response["message"]
            )

            flash(response["message"], "error")

        # Update threat alert status
        if already_blocked or response["success"]:
            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute(
                "UPDATE threat_alerts SET status = ? WHERE id = ?",
                ("Blocked", alert_id)
            )

            connection.commit()
            connection.close()

    else:
        save_audit_log(
            source_ip,
            "Administrator Approval",
            "DENIED"
        )

        flash(
            "Approval denied. Invalid administrator token.",
            "error"
        )

    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=False)
