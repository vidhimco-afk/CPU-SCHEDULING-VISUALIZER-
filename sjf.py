
def sjf(processes):

    remaining = processes.copy()

    current_time = 0
    gantt_chart = []
    results = []

    while remaining:

        # Find processes that have arrived
        available = [
            p for p in remaining
            if p["arrival"] <= current_time
        ]

        # If no process is available, CPU remains idle
        if not available:

            current_time = min(
                p["arrival"] for p in remaining
            )

            continue

        # Select process with shortest burst time
        process = min(
            available,
            key=lambda p: (p["burst"], p["arrival"], p["pid"])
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
