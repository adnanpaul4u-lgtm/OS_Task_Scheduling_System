from collections import deque


# ---------------------------------------------------------
# METRICS CALCULATION
# ---------------------------------------------------------

def calculate_metrics(processes, gantt):
    """Calculate process metrics and overall CPU performance."""

    results = []

    for p in processes:
        completion = p["completion"]
        turnaround = completion - p["arrival"]
        waiting = turnaround - p["burst"]

        results.append({
            "Process": p["id"],
            "Arrival Time": p["arrival"],
            "Burst Time": p["burst"],
            "Completion Time": completion,
            "Turnaround Time": turnaround,
            "Waiting Time": waiting
        })

    if not processes or not gantt:
        return {
            "results": results,
            "gantt": gantt,
            "avg_waiting": 0,
            "avg_turnaround": 0,
            "cpu_utilization": 0,
            "throughput": 0,
            "idle_time": 0,
            "total_time": 0
        }

    total_burst = sum(p["burst"] for p in processes)
    total_time = max(segment["end"] for segment in gantt)
    idle_time = sum(
        segment["end"] - segment["start"]
        for segment in gantt
        if segment["process"] == "IDLE"
    )

    cpu_utilization = (
        total_burst / total_time * 100 if total_time > 0 else 0
    )

    throughput = (
        len(processes) / total_time if total_time > 0 else 0
    )

    avg_waiting = (
        sum(r["Waiting Time"] for r in results) / len(results)
    )

    avg_turnaround = (
        sum(r["Turnaround Time"] for r in results) / len(results)
    )

    return {
        "results": results,
        "gantt": gantt,
        "avg_waiting": avg_waiting,
        "avg_turnaround": avg_turnaround,
        "cpu_utilization": cpu_utilization,
        "throughput": throughput,
        "idle_time": idle_time,
        "total_time": total_time
    }


# ---------------------------------------------------------
# FCFS SCHEDULING
# ---------------------------------------------------------

def fcfs_scheduling(processes):
    """First Come First Serve: non-preemptive scheduling."""

    jobs = sorted(
        [dict(p) for p in processes],
        key=lambda p: p["arrival"]
    )

    current_time = 0
    gantt = []

    for p in jobs:
        if current_time < p["arrival"]:
            gantt.append({
                "process": "IDLE",
                "start": current_time,
                "end": p["arrival"]
            })
            current_time = p["arrival"]

        start = current_time
        current_time += p["burst"]
        p["completion"] = current_time

        gantt.append({
            "process": p["id"],
            "start": start,
            "end": current_time
        })

    return calculate_metrics(jobs, gantt)


# ---------------------------------------------------------
# SJF SCHEDULING
# ---------------------------------------------------------

def sjf_scheduling(processes):
    """Shortest Job First: non-preemptive scheduling."""

    jobs = [dict(p) for p in processes]
    remaining = list(enumerate(jobs))

    current_time = 0
    gantt = []

    while remaining:
        available = [
            (index, p)
            for index, p in remaining
            if p["arrival"] <= current_time
        ]

        if not available:
            next_arrival = min(
                p["arrival"] for _, p in remaining
            )

            gantt.append({
                "process": "IDLE",
                "start": current_time,
                "end": next_arrival
            })

            current_time = next_arrival
            continue

        index, p = min(
            available,
            key=lambda item: (
                item[1]["burst"],
                item[1]["arrival"],
                item[0]
            )
        )

        start = current_time
        current_time += p["burst"]
        p["completion"] = current_time

        gantt.append({
            "process": p["id"],
            "start": start,
            "end": current_time
        })

        remaining = [
            item for item in remaining
            if item[0] != index
        ]

    return calculate_metrics(jobs, gantt)


# ---------------------------------------------------------
# ROUND ROBIN SCHEDULING
# ---------------------------------------------------------

def round_robin_scheduling(processes, quantum):
    """Round Robin: preemptive scheduling with a time quantum."""

    if quantum <= 0:
        raise ValueError("Time quantum must be greater than zero.")

    jobs = sorted(
        [dict(p) for p in processes],
        key=lambda p: p["arrival"]
    )

    if not jobs:
        return calculate_metrics([], [])

    remaining = {
        p["id"]: p["burst"] for p in jobs
    }

    completion = {}
    ready_queue = deque()
    gantt = []

    current_time = 0
    next_process = 0

    while next_process < len(jobs) or ready_queue:

        # If the queue is empty, move time to the next arrival.
        if not ready_queue:
            if next_process < len(jobs):
                next_arrival = jobs[next_process]["arrival"]

                if current_time < next_arrival:
                    gantt.append({
                        "process": "IDLE",
                        "start": current_time,
                        "end": next_arrival
                    })

                    current_time = next_arrival

            # Add all processes that have arrived.
            while (
                next_process < len(jobs)
                and jobs[next_process]["arrival"] <= current_time
            ):
                ready_queue.append(jobs[next_process]["id"])
                next_process += 1

        pid = ready_queue.popleft()

        start = current_time
        execution_time = min(quantum, remaining[pid])

        current_time += execution_time
        remaining[pid] -= execution_time

        gantt.append({
            "process": pid,
            "start": start,
            "end": current_time
        })

        # Add newly arrived processes before re-queuing this process.
        while (
            next_process < len(jobs)
            and jobs[next_process]["arrival"] <= current_time
        ):
            ready_queue.append(jobs[next_process]["id"])
            next_process += 1

        if remaining[pid] > 0:
            ready_queue.append(pid)
        else:
            completion[pid] = current_time

    # Store completion times for metrics calculation.
    for p in jobs:
        p["completion"] = completion[p["id"]]

    return calculate_metrics(jobs, gantt)
