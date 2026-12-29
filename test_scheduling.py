
from scheduling import (
    fcfs_scheduling,
    sjf_scheduling,
    round_robin_scheduling
)

processes = [
    {"id": "P1", "arrival": 0, "burst": 5},
    {"id": "P2", "arrival": 1, "burst": 3},
    {"id": "P3", "arrival": 2, "burst": 4},
    {"id": "P4", "arrival": 3, "burst": 2}
]

algorithms = {
    "FCFS": fcfs_scheduling(processes),
    "SJF": sjf_scheduling(processes),
    "Round Robin": round_robin_scheduling(processes, 2)
}

for name, result in algorithms.items():
    print("\n==========", name, "==========")

    for p in result["results"]:
        print(p)

    print("Average Waiting:", result["avg_waiting"])
    print("Average Turnaround:", result["avg_turnaround"])
    print("CPU Utilization:", result["cpu_utilization"], "%")
    print("Throughput:", result["throughput"])
    print("CPU Idle Time:", result["idle_time"])
    print("Gantt Chart:", result["gantt"])
