
def fcfs_scheduling(processes):
    processes = sorted(processes, key=lambda p: p["arrival"])

    current_time = 0
    results = []

    for p in processes:
        start_time = max(current_time, p["arrival"])
        completion_time = start_time + p["burst"]

        turnaround_time = completion_time - p["arrival"]
        waiting_time = turnaround_time - p["burst"]

        results.append({
            "Process": p["id"],
            "Arrival Time": p["arrival"],
            "Burst Time": p["burst"],
            "Start Time": start_time,
            "Completion Time": completion_time,
            "Turnaround Time": turnaround_time,
            "Waiting Time": waiting_time
        })

        current_time = completion_time

    return results
