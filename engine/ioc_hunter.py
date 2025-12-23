def hunt_iocs(events, iocs):
    alerts = []

    for event in events:
        if event.get("ip") in iocs["malicious_ips"]:
            alerts.append(("IOC_MATCH_IP", event))

        if event.get("process") in iocs["suspicious_processes"]:
            alerts.append(("IOC_PROCESS", event))

    return alerts
