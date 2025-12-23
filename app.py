from flask import Flask, render_template
import json

app = Flask(__name__)

def load_data():
    with open("alerts.json") as f:
        return json.load(f)

def severity(score):
    if score >= 80:
        return "Critical"
    elif score >= 50:
        return "High"
    elif score >= 20:
        return "Medium"
    return "Low"

@app.route("/")
def index():
    data = load_data()
    hosts = []

    for host, score in data["risk_per_host"].items():
        hosts.append({
            "name": host,
            "score": score,
            "severity": severity(score)
        })

    return render_template(
        "index.html",
        hosts=hosts,
        sigma_alerts=data["sigma_alerts"],
        ioc_alerts=data["ioc_alerts"]
    )

@app.route("/host/<hostname>")
def host_view(hostname):
    data = load_data()
    timeline = data["timeline"].get(hostname, [])
    score = data["risk_per_host"].get(hostname, 0)

    return render_template(
        "host.html",
        host=hostname,
        timeline=timeline,
        score=score,
        severity=severity(score)
    )

if __name__ == "__main__":
    app.run(debug=True)
