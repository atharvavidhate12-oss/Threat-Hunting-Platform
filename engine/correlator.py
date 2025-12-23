from collections import defaultdict

def correlate(events):
    timeline = defaultdict(list)

    for event in events:
        timeline[event["host"]].append(event)

    return timeline
