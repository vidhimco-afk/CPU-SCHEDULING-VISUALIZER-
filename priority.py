def priority_scheduling(processes):

    remaining = processes.copy()

    current_time = 0
    gantt_chart = []
    results = []

    while remaining:

        available = [
            p for p in remaining
            if p["arrival"] <= current_time
        ]

        if not available:
            current_time = min(
                p["arrival"] for p in remaining
            )
            continue

        process = min(
            available,
            key=lambda p: (
                p["priority"],
                p["arrival"],
                p["pid"]
            )
        )

        start_time = current_time

        current_time += process["burst"]

        completion_time = current_time

        turnaround_time = (
            completion_time - process["arrival"]
        )

        waiting_time = (
            turnaround_time - process["burst"]
        )

        response_time = (
            start_time - process["arrival"]
        )

        gantt_chart.append({
            "pid": process["pid"],
            "start": start_time,
            "end": completion_time
        })

        results.append({
            "pid": process["pid"],
            "arrival": process["arrival"],
            "burst": process["burst"],
            "priority": process["priority"],
            "ct": completion_time,
            "tat": turnaround_time,
            "wt": waiting_time,
            "rt": response_time
        })

        remaining.remove(process)

    return {
        "gantt": gantt_chart,
        "results": results
    }
