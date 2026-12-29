
from fcfs import fcfs_scheduling

processes = [
    {"id": "P1", "arrival": 0, "burst": 5},
    {"id": "P2", "arrival": 1, "burst": 3},
    {"id": "P3", "arrival": 2, "burst": 4}
]

results = fcfs_scheduling(processes)

for process in results:
    print(process)
