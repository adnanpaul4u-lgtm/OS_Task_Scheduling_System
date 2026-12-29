
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from scheduling import (
    fcfs_scheduling,
    sjf_scheduling,
    round_robin_scheduling
)

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="OS Task Scheduling System",
    page_icon="⚙️",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

# ---------------- PROFESSIONAL DARK THEME ----------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #0b1120;
    color: #e5e7eb;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #263449;
}

/* Headings */
h1, h2, h3 {
    color: #f8fafc !important;
    font-weight: 700;
}

/* Paragraphs and labels */
p, label, span {
    color: #cbd5e1;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #172554, #111827);
    border: 1px solid #263b70;
    padding: 20px;
    border-radius: 14px;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #60a5fa;
    font-weight: 700;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg, #2563eb, #3b82f6);
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: 600;
}

/* Button hover */
.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #1d4ed8;
    color: white;
    border: none;
}

/* Dataframes and tables */
[data-testid="stDataFrame"] {
    border: 1px solid #263449;
    border-radius: 10px;
}

/* Input fields */
.stTextInput input,
.stNumberInput input {
    background-color: #172033;
    color: white;
    border-radius: 8px;
}

/* Select boxes */
[data-baseweb="select"] > div {
    background-color: #172033;
    border-color: #334155;
}

/* Information boxes */
.stAlert {
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #263449;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------

if "processes" not in st.session_state:
    st.session_state.processes = [
        {"id": "P1", "arrival": 0, "burst": 5},
        {"id": "P2", "arrival": 1, "burst": 3},
        {"id": "P3", "arrival": 2, "burst": 4},
        {"id": "P4", "arrival": 3, "burst": 2}
    ]

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "last_algorithm" not in st.session_state:
    st.session_state.last_algorithm = None

# ---------------- SIDEBAR ----------------

st.sidebar.markdown("""
<div style="padding: 15px 5px;">
    <h2 style="color:#60a5fa;">⚡ OS SCHEDULER</h2>
    <p style="color:#94a3b8;">CPU Management System</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR NAVIGATION ----------------

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Process Management",
        "Scheduling Simulation",
        "Algorithm Comparison"
    ]
)

# ---------------- HELPER FUNCTION ----------------

def get_algorithm(name, processes, quantum):
    if name == "FCFS":
        return fcfs_scheduling(processes)

    elif name == "SJF":
        return sjf_scheduling(processes)

    else:
        return round_robin_scheduling(processes, quantum)


def show_metrics(result):
    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Avg Waiting",
        f"{result['avg_waiting']:.2f}"
    )

    col2.metric(
        "Avg Turnaround",
        f"{result['avg_turnaround']:.2f}"
    )

    col3.metric(
        "CPU Utilization",
        f"{result['cpu_utilization']:.2f}%"
    )

    col4.metric(
        "Throughput",
        f"{result['throughput']:.3f}"
    )

    col5.metric(
        "CPU Idle Time",
        result["idle_time"]
    )


def show_gantt(gantt):
    st.subheader("📊 Gantt Chart")

    fig, ax = plt.subplots(figsize=(12, 2.5))

    for segment in gantt:
        start = segment["start"]
        end = segment["end"]
        process = segment["process"]

        ax.barh(
            0,
            end - start,
            left=start,
            height=0.5,
            edgecolor="black"
        )

        ax.text(
            (start + end) / 2,
            0,
            process,
            ha="center",
            va="center",
            color="black",
            fontweight="bold"
        )

    if gantt:
        last_time = max(segment["end"] for segment in gantt)

        for segment in gantt:
            ax.text(
                segment["start"],
                -0.4,
                str(segment["start"]),
                ha="center"
            )

        ax.text(last_time, -0.4, str(last_time), ha="center")

    ax.set_yticks([])
    ax.set_xlabel("Time")
    ax.set_title("CPU Execution Timeline")
    ax.set_xlim(0, max(1, max(s["end"] for s in gantt)))
    ax.grid(axis="x", linestyle="--", alpha=0.4)

    st.pyplot(fig)
    plt.close(fig)


def show_results(result):
    st.subheader("📋 Process Results")

    df = pd.DataFrame(result["results"])
    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Results CSV",
        data=csv,
        file_name="scheduling_results.csv",
        mime="text/csv"
    )


# ---------------- DASHBOARD PAGE ----------------

if page == "Dashboard":

    st.title("⚙️ CPU Task Scheduling System")
    st.write("A simulation and comparison platform for CPU scheduling algorithms.")

    st.markdown("---")

    st.subheader("Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Processes", len(st.session_state.processes))
    col2.metric("Algorithms", 3)
    col3.metric("Scheduling Type", "CPU")

    st.markdown("---")

    st.subheader("Available Algorithms")

    a, b, c = st.columns(3)

    a.info("**FCFS**\n\nFirst Come First Serve")
    b.info("**SJF**\n\nShortest Job First (Non-preemptive)")
    c.info("**Round Robin**\n\nTime Quantum Based Scheduling")

    if st.session_state.last_result is not None:

        st.markdown("---")
        st.subheader("Last Simulation")

        st.write(
            f"Algorithm: **{st.session_state.last_algorithm}**"
        )

        show_metrics(st.session_state.last_result)


# ---------------- PROCESS MANAGEMENT PAGE ----------------

elif page == "Process Management":

    st.title("📝 Process Management")

    st.write("Add or remove processes for scheduling simulation.")

    with st.form("process_form"):

        process_id = st.text_input(
            "Process ID",
            placeholder="Example: P5"
        )

        arrival = st.number_input(
            "Arrival Time",
            min_value=0,
            value=0,
            step=1
        )

        burst = st.number_input(
            "Burst Time",
            min_value=1,
            value=2,
            step=1
        )

        submitted = st.form_submit_button("Add Process")

        if submitted:

            if not process_id.strip():
                st.error("Enter a process ID.")

            elif any(
                p["id"] == process_id.strip()
                for p in st.session_state.processes
            ):
                st.error("This process ID already exists.")

            else:
                st.session_state.processes.append({
                    "id": process_id.strip(),
                    "arrival": int(arrival),
                    "burst": int(burst)
                })

                st.success("Process added successfully!")
                st.rerun()

    st.markdown("---")

    st.subheader("Current Processes")

    if st.session_state.processes:

        process_df = pd.DataFrame(st.session_state.processes)
        st.dataframe(process_df, use_container_width=True)

        selected = st.selectbox(
            "Select process to remove",
            [p["id"] for p in st.session_state.processes]
        )

        if st.button("Remove Selected Process"):
            st.session_state.processes = [
                p for p in st.session_state.processes
                if p["id"] != selected
            ]

            st.session_state.last_result = None
            st.success("Process removed.")
            st.rerun()

        if st.button("Reset Default Processes"):
            st.session_state.processes = [
                {"id": "P1", "arrival": 0, "burst": 5},
                {"id": "P2", "arrival": 1, "burst": 3},
                {"id": "P3", "arrival": 2, "burst": 4},
                {"id": "P4", "arrival": 3, "burst": 2}
            ]

            st.session_state.last_result = None
            st.rerun()

    else:
        st.warning("No processes available. Add a process first.")


# ---------------- SIMULATION PAGE ----------------

elif page == "Scheduling Simulation":

    st.title("🚀 Scheduling Simulation")

    if not st.session_state.processes:
        st.warning("Please add processes before running a simulation.")

    else:

        algorithm = st.selectbox(
            "Select Scheduling Algorithm",
            ["FCFS", "SJF", "Round Robin"]
        )

        quantum = 2

        if algorithm == "Round Robin":
            quantum = st.number_input(
                "Time Quantum",
                min_value=1,
                value=2,
                step=1
            )

        if st.button("▶ Run Simulation", type="primary"):

            result = get_algorithm(
                algorithm,
                st.session_state.processes,
                quantum
            )

            st.session_state.last_result = result
            st.session_state.last_algorithm = algorithm

        result = st.session_state.last_result

        if result is not None:

            st.markdown("---")

            st.subheader(
                f"Results: {st.session_state.last_algorithm}"
            )

            show_metrics(result)
            show_gantt(result["gantt"])
            show_results(result)


# ---------------- ALGORITHM COMPARISON PAGE ----------------

elif page == "Algorithm Comparison":

    st.title("📈 Algorithm Comparison")

    if not st.session_state.processes:
        st.warning("Please add processes first.")

    else:

        quantum = st.number_input(
            "Round Robin Time Quantum",
            min_value=1,
            value=2,
            step=1
        )

        if st.button("Compare All Algorithms", type="primary"):

            algorithms = {
                "FCFS": fcfs_scheduling(st.session_state.processes),
                "SJF": sjf_scheduling(st.session_state.processes),
                "Round Robin": round_robin_scheduling(
                    st.session_state.processes,
                    quantum
                )
            }

            comparison = []

            for name, result in algorithms.items():

                comparison.append({
                    "Algorithm": name,
                    "Average Waiting": result["avg_waiting"],
                    "Average Turnaround": result["avg_turnaround"],
                    "CPU Utilization": result["cpu_utilization"],
                    "Throughput": result["throughput"],
                    "CPU Idle Time": result["idle_time"]
                })

            st.session_state.comparison = comparison

        if "comparison" in st.session_state:

            df = pd.DataFrame(st.session_state.comparison)

            st.subheader("Comparison Results")
            st.dataframe(df, use_container_width=True)

            st.subheader("Average Waiting Time Comparison")

            chart_df = df.set_index("Algorithm")[
                ["Average Waiting"]
            ]

            st.bar_chart(chart_df)

            st.subheader("Average Turnaround Time Comparison")

            chart_df = df.set_index("Algorithm")[
                ["Average Turnaround"]
            ]

            st.bar_chart(chart_df)

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                "⬇️ Download Comparison CSV",
                data=csv,
                file_name="algorithm_comparison.csv",
                mime="text/csv"
            )
