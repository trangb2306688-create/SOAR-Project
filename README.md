# SOAR Security Dashboard

**Security Automation and Orchestration (SOAR)**

A rule-based SOAR project for detecting SSH brute-force attacks, managing administrator approval, simulating security responses, and visualizing security events through a web dashboard.

## 1. Project Overview

This project demonstrates a simple Security Automation and Orchestration workflow. It analyzes authentication logs to detect suspicious SSH login activities and generates threat alerts when the number of failed login attempts reaches a predefined threshold.

The system uses administrator approval before executing a simulated IP-blocking action.

## 2. Main Features

- **SSH Brute-Force Detection:** Detects suspicious IP addresses based on failed login attempts.
- **Threat Alert Management:** Stores detected security alerts in an SQLite database.
- **Playbook Engine:** Selects an appropriate response playbook for detected threats.
- **Administrator Approval:** Verifies administrator authorization before response execution.
- **Simulated IP Blocking:** Demonstrates IP-blocking behavior without modifying the actual system firewall.
- **Audit Logging:** Records approval and response activities.
- **Security Dashboard:** Displays threat statistics, charts, recent alerts, and simulated blocked IP addresses.
- **Duplicate Log Prevention:** Uses SHA-256 file hashing to skip previously processed log files when their contents remain unchanged.

## 3. System Workflow

```text
Authentication Logs
        |
        v
Threat Detection
        |
        v
Playbook Selection
        |
        v
Administrator Approval
        |
        v
Simulated IP Blocking
        |
        v
Database and Audit Logs
        |
        v
SOAR Dashboard
```

## 4. Technologies Used

- Python 3.13
- Flask 3.1.3
- SQLite
- HTML5
- CSS3
- JavaScript
- Chart.js (data visualization)
- python-dotenv (environment configuration)

## 5. Project Structure

```text
SOAR-Project/
├── app/
│   ├── approval/
│   ├── database/
│   ├── detection/
│   ├── playbooks/
│   ├── response/
│   ├── static/
│   ├── templates/
│   ├── dashboard.py
│   └── workflow.py
├── docs/
├── logs/
│   └── auth.log
├── tests/
├── .env.example
├── .gitignore
├── app.py
└── requirements.txt
```

## 6. Installation and Setup

### Prerequisites

- Python 3.13 or compatible version
- Git
- A web browser

### Step 1: Clone the repository

```bash
git clone <REPOSITORY_URL>
cd SOAR-Project
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file in the project root based on `.env.example`.

Configure the following variables:

```env
VERIFICATION_TOKEN=your_admin_token
SECRET_KEY=your_secret_key
```

Replace the example values with your own configuration.

### Step 5: Initialize the database

```bash
python -m app.database.db
```

### Step 6: Run the SOAR workflow

```bash
python -m app.workflow
```

### Step 7: Start the dashboard

```bash
python app.py
```

Open the following address in your browser:

http://127.0.0.1:5000

## 7. Detection Configuration

The current detection rule identifies an SSH brute-force event when an IP address has at least **5 failed login attempts** in the authentication log.

The system assigns High severity to detected events.

## 8. Security Notice

This project is developed for educational and demonstration purposes.

- IP blocking is simulated only.
- The application does not modify actual firewall rules.
- Authentication logs are sample data.
- Administrator credentials and secret keys must be configured locally using environment variables.
- The Flask development server is intended for local testing only.

## 9. Project Information

**Course:** Network Security

**Project:** Security Automation and Orchestration (SOAR)

**Academic Year:** 2026

<<<<<<< HEAD
**Team Members:**
Le Thuy Trang - B2306688 (Team Leader)
Lam Thi My An - B2306654 (Team Member)
Pham Nguyen Tuong Vy - B2206025 (Team Member)
=======
**Team Members:** Le Thuy Trang, Lam Thi My An, Pham Nguyen Tuong Vy
>>>>>>> 5aa7288ef7a759af31a7a8dfbcc1f74dff2c605e
