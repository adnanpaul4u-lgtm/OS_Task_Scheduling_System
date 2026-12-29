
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


# ---------------- MODERN LIGHT PRODUCT DESIGN ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
  --ink: #172033;
  --muted: #667085;
  --line: #e6eaf0;
  --surface: #ffffff;
  --canvas: #f5f7fb;
  --blue: #3157d5;
  --teal: #0f9f91;
}
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: var(--canvas); color: var(--ink); }
.block-container { max-width: 1440px; padding: 2rem 2.2rem 3rem; }
h1, h2, h3 { color: var(--ink) !important; letter-spacing: -.035em; font-weight: 800 !important; }
h1 { font-size: 2.25rem !important; }
h2 { font-size: 1.55rem !important; }
h3 { font-size: 1.15rem !important; }
p, label, [data-testid="stMarkdownContainer"] { color: #475467; }
hr { border: 0; border-top: 1px solid var(--line); margin: 1.6rem 0; }


.sidebar-brand {
  display: flex; align-items: center; gap: .75rem;
  padding: .7rem .35rem 1.15rem;
}
.sidebar-brand-icon {
  display: flex; align-items: center; justify-content: center;
  width: 2.7rem; height: 2.7rem; border-radius: 12px;
  color: #fff; font-size: 1.35rem;
  background: linear-gradient(145deg, #4777ed, #2448b7);
  box-shadow: 0 6px 16px rgba(30,70,180,.35);
}
.sidebar-brand-title {
  color: #fff; font-size: 1.02rem; font-weight: 800;
  letter-spacing: .045em;
}
.sidebar-brand-subtitle {
  color: #9fb2d2; font-size: .58rem; font-weight: 700;
  letter-spacing: .12em; margin-top: .2rem;
}
.sidebar-divider {
  height: 1px; margin: .1rem .25rem 1.15rem;
  background: linear-gradient(90deg, rgba(155,180,225,.35), rgba(155,180,225,0));
}
\n/* Sidebar - modern navigation */
[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #101b33 0%, #172b4d 100%);
  border-right: 1px solid #263b60;
}
[data-testid="stSidebar"] > div:first-child { padding: 1.35rem .9rem; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2 { color: #fff !important; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #b8c7df !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] > label {
  color: #91a6c7 !important;
  font-size: .7rem !important;
  font-weight: 800 !important;
  letter-spacing: .13em;
  text-transform: uppercase;
  margin: .9rem 0 .55rem;
}
[data-testid="stSidebar"] [role="radiogroup"] { gap: .55rem; }
[data-testid="stSidebar"] [role="radiogroup"] label {
  background: rgba(255,255,255,.045);
  border: 1px solid rgba(190,210,245,.12);
  border-radius: 11px;
  padding: .72rem .8rem;
  transition: background .15s ease, border-color .15s ease;
}
[data-testid="stSidebar"] [role="radiogroup"] label p {
  color: #dce7f8 !important;
  font-weight: 600;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {
  background: rgba(76,119,220,.22);
  border-color: #668ce8;
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
  background: linear-gradient(100deg, #3157d5, #416fe4);
  border-color: #7fa0ff;
  box-shadow: 0 5px 14px rgba(20,55,145,.28);
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p {
  color: #ffffff !important;
  font-weight: 800;
}
[data-testid="stSidebar"] [role="radiogroup"] label [data-testid="stMarkdownContainer"] p {
  margin: 0;
}

/* Top-level metric cards */
[data-testid="stMetric"] {
  background: #fff;
  border: 1px solid #e7ebf2;
  border-radius: 15px;
  padding: 1rem 1.15rem;
  box-shadow: 0 5px 18px rgba(16, 24, 40, .045);
  min-height: 105px;
}
[data-testid="stMetricLabel"] { color: #667085 !important; font-weight: 600 !important; }
[data-testid="stMetricValue"] { color: #1d2b4f !important; font-weight: 800 !important; }

/* Controls - high contrast button labels */
.stButton > button, .stDownloadButton > button,
[data-testid="stFormSubmitButton"] > button {
  background: #3157d5 !important;
  color: #ffffff !important;
  border: 1px solid #3157d5 !important;
  border-radius: 9px;
  min-height: 2.65rem;
  font-weight: 700;
  box-shadow: 0 4px 10px rgba(49,87,213,.16);
}
.stButton > button *,
.stDownloadButton > button *,
[data-testid="stFormSubmitButton"] > button * {
  color: #ffffff !important;
  opacity: 1 !important;
}
.stButton > button:hover, .stDownloadButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover {
  background: #1e3a8a !important;
  border-color: #1e3a8a !important;
  color: #ffffff !important;
}
.stButton > button:hover *,
.stDownloadButton > button:hover *,
[data-testid="stFormSubmitButton"] > button:hover * {
  color: #ffffff !important;
}
.stTextInput input, .stNumberInput input, .stTextArea textarea {
  background: #fff !important; color: #172033 !important;
  border: 1px solid #d8dee9 !important; border-radius: 9px !important;
}
[data-baseweb="select"] > div {
  background: #fff; border-color: #d8dee9; border-radius: 9px;
}
[data-testid="stForm"] {
  background: #fff; border: 1px solid #e6eaf0;
  border-radius: 15px; padding: 1.3rem;
  box-shadow: 0 5px 18px rgba(16,24,40,.035);
}
[data-testid="stDataFrame"], [data-testid="stTable"] {
  background: #fff; border: 1px solid #e6eaf0;
  border-radius: 12px; overflow: hidden;
}
.stAlert { border-radius: 10px; }


/* Process Management workspace */
.pm-hero {
  background: linear-gradient(115deg, #14264b 0%, #254a91 65%, #3475a8 100%);
  border-radius: 20px; padding: 1.8rem 2rem; margin: .2rem 0 1.35rem;
  box-shadow: 0 12px 28px rgba(24,54,111,.12);
}
.pm-kicker { color: #a9c8ff; font-size: .7rem; font-weight: 800; letter-spacing: .16em; }
.pm-heading { color: #fff; font-size: 2rem; font-weight: 800; letter-spacing: -.04em; margin-top: .35rem; }
.pm-subtitle { color: #e1eaff; font-size: .94rem; margin-top: .35rem; }
.pm-section-label { color: #3157d5; font-size: .72rem; font-weight: 800; letter-spacing: .13em; margin: .5rem 0 1rem; }
.pm-panel-intro { display: flex; align-items: center; gap: .8rem; margin: .2rem 0 1rem; }
.pm-panel-icon { width: 2.45rem; height: 2.45rem; display: flex; align-items: center; justify-content: center;
  border-radius: 11px; background: #eaf0ff; color: #3157d5; font-size: 1.45rem; font-weight: 700; }
.pm-panel-icon.pm-blue { background: #e7f7f5; color: #0f9f91; }
.pm-panel-title { color: #172033; font-weight: 800; font-size: 1.05rem; }
.pm-panel-note { color: #667085; font-size: .82rem; margin-top: .1rem; }
.pm-footer-note { margin-top: 1.2rem; padding: 1rem 1.2rem; background: #edf3ff;
  border: 1px solid #dce7ff; border-radius: 12px; color: #475467; font-size: .88rem; }
.pm-footer-note strong { color: #1d3d83; }
\n/* Dashboard hero and algorithm tiles */
.hero-panel {
  background: linear-gradient(112deg, #14264b 0%, #254a91 62%, #3475a8 100%);
  border: 0; border-radius: 20px; padding: 2rem 2.1rem;
  margin-bottom: 1.6rem; box-shadow: 0 12px 30px rgba(24,54,111,.13);
}
.hero-panel h1 { color: #fff !important; font-size: 2.45rem !important; }
.hero-kicker {
  color: #a9c8ff; font-size: .75rem; font-weight: 800;
  letter-spacing: .14em; text-transform: uppercase;
}
.hero-subtitle { color: #e1eaff; font-size: 1rem; margin-top: .55rem; }
.algorithm-card {
  background: #fff; border: 1px solid #e5eaf2;
  border-radius: 15px; padding: 1.25rem;
  min-height: 150px; box-shadow: 0 7px 20px rgba(16,24,40,.045);
  border-top: 3px solid #5575dc;
}
.algorithm-card .tag {
  display: inline-block; color: #3157d5; background: #edf2ff;
  border-radius: 6px; padding: .28rem .55rem;
  font-size: .75rem; font-weight: 800; margin-bottom: .8rem;
}
.algorithm-card .name { color: #172033; font-size: 1.05rem; font-weight: 800; margin-bottom: .4rem; }
.algorithm-card .desc { color: #667085; font-size: .88rem; line-height: 1.55; }

@media (max-width: 768px) {
  .block-container { padding: 1rem 1rem 2rem; }
  h1, .hero-panel h1 { font-size: 1.75rem !important; }
  .hero-panel { padding: 1.4rem; }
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
<div class="sidebar-brand">
    <div class="sidebar-brand-icon">⚙</div>
    <div>
        <div class="sidebar-brand-title">OS SCHEDULER</div>
        <div class="sidebar-brand-subtitle">CPU MANAGEMENT SYSTEM</div>
    </div>
</div>
<div class="sidebar-divider"></div>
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

    fig, ax = plt.subplots(figsize=(12, 2.8))
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#f8faff")

    for segment in gantt:
        start = segment["start"]
        end = segment["end"]
        process = segment["process"]

        ax.barh(
            0,
            end - start,
            left=start,
            height=0.5,
            edgecolor="#3157d5",
            color="#5575dc",
            linewidth=1.2
        )

        ax.text(
            (start + end) / 2,
            0,
            process,
            ha="center",
            va="center",
            color="#ffffff",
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
    ax.set_xlabel("Time", color="#475467", labelpad=10)
    ax.set_title("CPU Execution Timeline", color="#172033", pad=14, fontweight="bold")
    ax.tick_params(axis="x", colors="#475467")
    for spine in ax.spines.values():
        spine.set_color("#d9e0eb")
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

    st.markdown("""
    <div class="hero-panel">
      <div class="hero-kicker">Operating Systems • Project Dashboard</div>
      <h1 style="margin:.45rem 0 0 0;color:#f8fafc;">CPU Task Scheduling System</h1>
      <div class="hero-subtitle">Simulate, analyze, and compare CPU scheduling algorithms in one workspace.</div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("System Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Processes", len(st.session_state.processes))
    col2.metric("Algorithms", 3)
    col3.metric("Scheduling Type", "CPU")

    st.markdown("---")

    st.subheader("Available Algorithms")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="algorithm-card">
          <div class="tag">01 · FCFS</div>
          <div class="name">First Come, First Served</div>
          <div class="desc">Executes processes in the order they arrive in the ready queue.</div>
        </div>""", unsafe_allow_html=True)
    with b:
        st.markdown("""
        <div class="algorithm-card">
          <div class="tag">02 · SJF</div>
          <div class="name">Shortest Job First</div>
          <div class="desc">Selects the available process with the shortest burst time.</div>
        </div>""", unsafe_allow_html=True)
    with c:
        st.markdown("""
        <div class="algorithm-card">
          <div class="tag">03 · ROUND ROBIN</div>
          <div class="name">Time Quantum Scheduling</div>
          <div class="desc">Shares CPU time fairly by assigning each process a fixed time slice.</div>
        </div>""", unsafe_allow_html=True)

    if st.session_state.last_result is not None:

        st.markdown("---")
        st.subheader("Last Simulation")

        st.write(
            f"Algorithm: **{st.session_state.last_algorithm}**"
        )

        show_metrics(st.session_state.last_result)


# ---------------- PROCESS MANAGEMENT PAGE ----------------

elif page == "Process Management":

    st.markdown("""
    <div class="pm-hero">
      <div class="pm-kicker">WORKSPACE / PROCESS CONTROL</div>
      <div class="pm-heading">Process Management</div>
      <div class="pm-subtitle">Create, organize, and manage the processes used in your CPU scheduling simulations.</div>
    </div>
    """, unsafe_allow_html=True)

    total = len(st.session_state.processes)
    total_burst = sum(p["burst"] for p in st.session_state.processes)
    first_arrival = min((p["arrival"] for p in st.session_state.processes), default=0)

    m1, m2, m3 = st.columns(3)
    m1.metric("Total Processes", total)
    m2.metric("Total Burst Time", f"{total_burst} units")
    m3.metric("Earliest Arrival", f"{first_arrival} units")

    st.markdown('<div class="pm-section-label">PROCESS WORKSPACE</div>', unsafe_allow_html=True)
    left, right = st.columns([0.85, 1.35], gap="large")

    with left:
        st.markdown("""
        <div class="pm-panel-intro">
          <div class="pm-panel-icon">＋</div>
          <div>
            <div class="pm-panel-title">Add a new process</div>
            <div class="pm-panel-note">Enter the process details below.</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        with st.form("process_form", clear_on_submit=True):
            process_id = st.text_input("Process ID", placeholder="e.g. P5")
            arrival = st.number_input("Arrival Time", min_value=0, value=0, step=1,
                                      help="Time at which the process enters the ready queue.")
            burst = st.number_input("Burst Time", min_value=1, value=2, step=1,
                                    help="CPU time required by this process.")
            submitted = st.form_submit_button("＋  Add Process", use_container_width=True)

            if submitted:
                clean_id = process_id.strip()
                if not clean_id:
                    st.error("Enter a process ID.")
                elif any(p["id"].lower() == clean_id.lower() for p in st.session_state.processes):
                    st.error("This process ID already exists.")
                else:
                    st.session_state.processes.append({
                        "id": clean_id,
                        "arrival": int(arrival),
                        "burst": int(burst)
                    })
                    st.session_state.last_result = None
                    st.success(f"Process {clean_id} added successfully.")
                    st.rerun()

        st.caption("Tip: Each process needs a unique ID, an arrival time, and a burst time.")

    with right:
        st.markdown("""
        <div class="pm-panel-intro">
          <div class="pm-panel-icon pm-blue">▤</div>
          <div>
            <div class="pm-panel-title">Process queue</div>
            <div class="pm-panel-note">Review the processes currently available for simulation.</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        if st.session_state.processes:
            process_df = pd.DataFrame(st.session_state.processes)
            process_df.columns = ["Process ID", "Arrival Time", "Burst Time"]
            st.dataframe(process_df, use_container_width=True, hide_index=True, height=260)

            st.markdown("**Manage existing processes**")
            selected = st.selectbox(
                "Choose a process to remove",
                [p["id"] for p in st.session_state.processes],
                label_visibility="collapsed"
            )
            action1, action2 = st.columns(2)
            with action1:
                if st.button("Remove Process", use_container_width=True, type="primary"):
                    st.session_state.processes = [
                        p for p in st.session_state.processes if p["id"] != selected
                    ]
                    st.session_state.last_result = None
                    st.rerun()
            with action2:
                if st.button("Reset Defaults", use_container_width=True):
                    st.session_state.processes = [
                        {"id": "P1", "arrival": 0, "burst": 5},
                        {"id": "P2", "arrival": 1, "burst": 3},
                        {"id": "P3", "arrival": 2, "burst": 4},
                        {"id": "P4", "arrival": 3, "burst": 2}
                    ]
                    st.session_state.last_result = None
                    st.rerun()
        else:
            st.info("Your process queue is empty. Use the form to add your first process.")

    st.markdown("""
    <div class="pm-footer-note">
      <strong>Ready for simulation?</strong>
      Your process queue will be used by FCFS, SJF, and Round Robin scheduling algorithms.
    </div>
    """, unsafe_allow_html=True)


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
