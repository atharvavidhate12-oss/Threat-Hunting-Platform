import json
from engine.parser import load_logs
from engine.ioc_hunter import hunt_iocs
from engine.sigma_engine import load_rules, apply_rules
from engine.correlator import correlate
from engine.risk_engine import calculate_risk

logs = load_logs("logs/windows.log")
rules = load_rules("rules/sigma_rules.yaml")

with open("iocs/iocs.json") as f:
    iocs = json.load(f)

ioc_alerts = hunt_iocs(logs, iocs)
sigma_alerts = apply_rules(logs, rules)

risk = calculate_risk(sigma_alerts)
timeline = correlate(logs)

output = {
    "ioc_alerts": ioc_alerts,
    "sigma_alerts": sigma_alerts,
    "risk_per_host": risk,
    "timeline": timeline
}

with open("alerts.json", "w") as f:
    json.dump(output, f, indent=4)

print("✅ Threat Hunting Completed")
