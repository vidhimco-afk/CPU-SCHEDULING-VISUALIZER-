
def fcfs(processes):

    # Sort processes by arrival time
    processes = sorted(
        processes,
        key=lambda p: p["arrival"]
    )

    current_time = 0
    gantt_chart = []
    results = []

    for process in processes:

        # Handle CPU idle time
        if current_time < process["arrival"]:
            current_time = process["arrival"]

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

    return {
        "gantt": gantt_chart,
        "results": results
    }
