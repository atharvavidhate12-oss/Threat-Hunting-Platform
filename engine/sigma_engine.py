import yaml

def load_rules(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def apply_rules(events, rules):
    detections = []

    for rule in rules:
        for event in events:
            if event["source"] != rule["logsource"]:
                continue

            matched = True
            for key, values in rule["detection"].items():
                if key == "command_line_contains":
                    if not any(v in event.get("command_line", "") for v in values):
                        matched = False
                else:
                    if event.get(key) not in values:
                        matched = False

            if matched:
                detections.append((rule["id"], rule["score"], event))

    return detections
