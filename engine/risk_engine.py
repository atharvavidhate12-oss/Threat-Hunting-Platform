def calculate_risk(detections):
    host_scores = {}

    for rule_id, score, event in detections:
        host = event["host"]
        host_scores.setdefault(host, 0)
        host_scores[host] += score

    return host_scores
