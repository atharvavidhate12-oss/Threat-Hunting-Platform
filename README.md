🛡️ Threat Hunting Platform (Offline SIEM-Like)
📌 Overview

The Threat Hunting Platform is an offline, SIEM-like detection system designed to simulate real-world blue-team and SOC workflows.
It ingests log data, hunts Indicators of Compromise (IOCs), applies Sigma-style detection rules, correlates events across sources, and assigns risk scores per host, all without relying on external services.

This project demonstrates threat detection engineering, log correlation, and security analytics, similar to platforms like Splunk, Elastic SIEM, or Microsoft Sentinel — but built fully offline.

🎯 Key Features

🔍 IOC Hunting

Matches malicious IPs, processes, and indicators across logs

📜 Sigma-Style Rules (Simplified)

YAML-based detection rules inspired by Sigma

🔗 Event Correlation

Correlates events across time, source, and host

📊 Risk Scoring per Host

Aggregates detections into host-level severity

🖥️ Web Dashboard

Flask-based SOC dashboard with drill-down views

📴 Fully Offline

No internet or cloud dependency

⚙️ How It Works

Log Parsing

Logs are normalized into a common event schema

IOC Hunting

Events are matched against offline threat intelligence

Rule Detection

Sigma-style rules detect suspicious behavior

Correlation

Events are grouped per host to identify attack chains

Risk Scoring

Each detection contributes to a host risk score

Visualization

Results are displayed in a SOC-style web dashboard

🚀 Installation & Setup
Prerequisites

Python 3.9+

Flask

PyYAML

Install Dependencies
pip install flask pyyaml

▶️ Running the Platform
1️⃣ Run the Detection Engine
python main.py


This generates alerts.json.

2️⃣ Start the Web Dashboard
python app.py

3️⃣ Open in Browser
http://127.0.0.1:5000

🖥️ Dashboard Views

Host Risk Overview

Risk score & severity per host

Sigma Alerts

Rule-based detections

IOC Matches

Indicator-based detections

Host Drill-Down

Timeline view of correlated events

🧠 Severity Levels
Score Range	Severity
0 – 20	Low
21 – 50	Medium
51 – 80	High
80+	Critical
🔐 Use Cases

Threat hunting practice

SOC analyst training

Blue-team portfolio project

Detection engineering demonstrations

Offline lab environments

🚧 Future Enhancements

MITRE ATT&CK technique mapping

Search & filtering in dashboard

Case management (open/close incidents)

Timeline visualizations

Export to CSV / JSON

FastAPI + React frontend

⚠️ Disclaimer

This project is for educational and defensive security purposes only.
Do not use it for unauthorized monitoring or illegal activities.

👤 Author

Atharva Vidhate
GitHub: atharvavidhate12-oss