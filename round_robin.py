def round_robin(processes, quantum):

    remaining = {
        p["pid"]: p["burst"]
        for p in processes
    }

    arrival = {
        p["pid"]: p["arrival"]
        for p in processes
    }

    first_start = {}
    completion = {}

    gantt_chart = []
    queue = []

    processes = sorted(
        processes,
        key=lambda p: (p["arrival"], p["pid"])
    )

    current_time = 0
    index = 0

    while index < len(processes) or queue:

        if not queue:
            current_time = max(
                current_time,
                processes[index]["arrival"]
            )

            while (
                index < len(processes)
                and processes[index]["arrival"] <= current_time
            ):
                queue.append(processes[index]["pid"])
                index += 1

        pid = queue.pop(0)

        if pid not in first_start:
            first_start[pid] = current_time

        start_time = current_time

        execution_time = min(
            quantum,
            remaining[pid]
        )

        current_time += execution_time
        remaining[pid] -= execution_time

        gantt_chart.append({
            "pid": pid,
            "start": start_time,
            "end": current_time
        })

        while (
            index < len(processes)
            and processes[index]["arrival"] <= current_time
        ):
            queue.append(processes[index]["pid"])
            index += 1

        if remaining[pid] > 0:
            queue.append(pid)
        else:
            completion[pid] = current_time

    results = []

    for p in processes:

        pid = p["pid"]

        ct = completion[pid]
        tat = ct - p["arrival"]
        wt = tat - p["burst"]
        rt = first_start[pid] - p["arrival"]

        results.append({
            "pid": pid,
            "arrival": p["arrival"],
            "burst": p["burst"],
            "priority": p["priority"],
            "ct": ct,
            "tat": tat,
            "wt": wt,
            "rt": rt
        })

    return {
        "gantt": gantt_chart,
        "results": results
    }