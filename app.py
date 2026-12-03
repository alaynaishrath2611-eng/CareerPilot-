
import streamlit as st
import pandas as pd
from datetime import datetime

from career_engine import (
    match_careers,
    analyze_skill_gap,
    generate_learning_roadmap
)

from agent_tracker import (
    initialize_tracker,
    start_agent,
    update_agent,
    complete_agent,
    fail_agent,
    get_agent_summary
)



# ==========================================
# PAGE CONFIGURATION
# ==========================================

import streamlit as st

st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🚀",
    layout="wide"
)


# ==========================================
# CUSTOM DASHBOARD DESIGN - PASTEL THEME
# ==========================================


st.markdown("""
<style>

/* Main background */
.stApp {
    background: #F8F7FF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Headings */
h1 {
    color: #37305E !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #514477 !important;
    font-weight: 700 !important;
}

/* Sidebar background */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #263653,
        #394B6B
    );
}

/* Sidebar text */
section[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* SIDEBAR AGENT MONITOR CARDS */
section[data-testid="stSidebar"] [data-testid="stMetric"] {
    background: #E9E3FA !important;
    padding: 18px !important;
    border-radius: 16px !important;
    border: 1px solid #D4C8F0 !important;
    box-shadow: 0 3px 10px rgba(0,0,0,0.08);
    margin-bottom: 12px;
}

/* Metric labels */
section[data-testid="stSidebar"] [data-testid="stMetricLabel"],
section[data-testid="stSidebar"] [data-testid="stMetricLabel"] * {
    color: #594B7A !important;
    font-weight: 600 !important;
}

/* Metric values */
section[data-testid="stSidebar"] [data-testid="stMetricValue"],
section[data-testid="stSidebar"] [data-testid="stMetricValue"] * {
    color: #30234F !important;
    font-weight: 800 !important;
}

/* Sidebar captions */
section[data-testid="stSidebar"] .stCaption,
section[data-testid="stSidebar"] .stCaption * {
    color: #E3E8F5 !important;
}

/* Sidebar progress bar */
section[data-testid="stSidebar"] [data-testid="stProgress"] > div {
    background: #DCD5F2 !important;
    border-radius: 10px;
}

section[data-testid="stSidebar"] [data-testid="stProgress"] > div > div {
    background: #B9A4EA !important;
}

/* Main dashboard metric cards */
[data-testid="stMetric"] {
    background: #F0EAFE;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #DED4F5;
    box-shadow: 0 3px 12px rgba(0,0,0,0.04);
}

[data-testid="stMetricLabel"] {
    color: #65558A !important;
}

[data-testid="stMetricValue"] {
    color: #35265B !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(
        90deg,
        #A78BFA,
        #818CF8
    );
    color: white !important;
    border-radius: 12px;
    font-weight: 700;
    border: none;
    padding: 10px 20px;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #8B72E8,
        #6366F1
    );
    color: white !important;
}

/* Input fields */
.stTextInput input {
    border-radius: 10px;
}

/* =====================================
   LOAD A DEMO STUDENT DROPDOWN FIX
   ===================================== */

/* Selectbox background */
section[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #E9E3FA !important;
    border: 1px solid #C9B9EC !important;
    border-radius: 10px !important;
}

/* Selected option text */
section[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] span {
    color: #30234F !important;
    -webkit-text-fill-color: #30234F !important;
}

/* Dropdown input */
section[data-testid="stSidebar"] [data-testid="stSelectbox"] input {
    color: #30234F !important;
    -webkit-text-fill-color: #30234F !important;
}

/* Dropdown arrow */
section[data-testid="stSidebar"] [data-testid="stSelectbox"] svg {
    fill: #514477 !important;
    color: #514477 !important;
}

/* Dropdown menu */
[data-baseweb="popover"] {
    background-color: #F3EEFF !important;
}

[data-baseweb="menu"] {
    background-color: #F3EEFF !important;
}

/* Dropdown options text */
[data-baseweb="menu"] [role="option"] {
    color: #30234F !important;
}

/* Dropdown hover */
[data-baseweb="menu"] [role="option"]:hover {
    background-color: #DED4F5 !important;
}

/* Expanders */
.streamlit-expanderHeader {
    background: #EEE9FA;
    border-radius: 10px;
    color: #40345F !important;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #DDD4F0;
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #DDD6EF;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# YOUR EXISTING CODE CONTINUES BELOW
# ==========================================

st.title("🚀 CareerPilot AI")




st.markdown("""
<div style="
    background: linear-gradient(120deg,#14243B,#2563EB);
    padding:35px;
    border-radius:20px;
    margin-bottom:25px;
">
    <h1 style="color:white !important;
        font-size:38px;">
        🚀 CareerPilot AI
    </h1>
    <h3 style="color:#DCEAFE !important;">
        Your Personal AI Career Architect
    </h3>
    <p style="color:#E0E7FF;">
        Discover your career direction, identify skill gaps
        and build your personalized learning roadmap.
    </p>
</div>
""", unsafe_allow_html=True)


st.write(
    "Discover your career direction, identify missing skills "
    "and build your personalized learning roadmap."
)


# ==========================================
# SESSION STATE
# ==========================================

if "agent_tracker" not in st.session_state:
    st.session_state.agent_tracker = initialize_tracker()

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "execution_history" not in st.session_state:
    st.session_state.execution_history = []


# ==========================================
# DEMO PROFILES
# ==========================================

DEMO_PROFILES = {
    "Aarav - AI Enthusiast": {
        "name": "Aarav",
        "domain": "Artificial Intelligence",
        "hours": 10,
        "skills": {
            "Python": 3,
            "Mathematics": 3,
            "Statistics": 2,
            "Machine Learning": 2,
            "Deep Learning": 1,
            "SQL": 2,
            "Git": 2
        }
    },

    "Ananya - Creative Developer": {
        "name": "Ananya",
        "domain": "Software Development",
        "hours": 8,
        "skills": {
            "HTML": 4,
            "CSS": 4,
            "JavaScript": 3,
            "React": 2,
            "Git": 2,
            "API Integration": 1,
            "Responsive Design": 3
        }
    }
}


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🎓 CareerPilot")
st.sidebar.caption("Your AI Career Mentor")

demo_choice = st.sidebar.selectbox(
    "Load a demo student",
    ["Custom Student"] + list(DEMO_PROFILES.keys())
)

if demo_choice != "Custom Student":
    demo = DEMO_PROFILES[demo_choice]
    default_name = demo["name"]
    default_domain = demo["domain"]
    default_hours = demo["hours"]
else:
    demo = None
    default_name = ""
    default_domain = "Artificial Intelligence"
    default_hours = 10


# ==========================================
# STUDENT PROFILE
# ==========================================

st.header("👩‍🎓 Student Profile")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input(
        "Student Name",
        value=default_name
    )

    domains = [
        "Artificial Intelligence",
        "Data Science",
        "Software Development",
        "Cybersecurity"
    ]

    domain = st.selectbox(
        "Preferred Domain",
        domains,
        index=domains.index(default_domain)
    )

with col2:
    year = st.selectbox(
        "Academic Year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    )

    marks = st.slider(
        "Academic Percentage",
        40, 100, 75
    )

    hours = st.slider(
        "Study Hours Per Week",
        2, 40, default_hours
    )


# ==========================================
# TECHNICAL SKILLS
# ==========================================

st.divider()
st.header("🧠 Your Technical Skills")

all_skills = [
    "Python",
    "Mathematics",
    "Statistics",
    "Machine Learning",
    "Deep Learning",
    "SQL",
    "Git",
    "Model Deployment",
    "Pandas",
    "Data Visualization",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "API Integration",
    "Responsive Design",
    "Java",
    "Data Structures",
    "API Development",
    "Database Design",
    "Networking",
    "Linux",
    "Cybersecurity Fundamentals",
    "Operating Systems"
]

default_skills = demo["skills"] if demo else {
    "Python": 1,
    "Mathematics": 1,
    "Statistics": 1,
    "Machine Learning": 0,
    "Deep Learning": 0,
    "SQL": 1,
    "Git": 1,
    "HTML": 1,
    "CSS": 1,
    "JavaScript": 1
}
student_skills = {}

for index, skill in enumerate(all_skills):
    if index % 3 == 0:
        cols = st.columns(3)

    with cols[index % 3]:
        student_skills[skill] = st.slider(
            skill,
            0, 5,
            default_skills.get(skill, 0),
            key=f"skill_{skill}"
        )

st.caption("0 = No knowledge | 5 = Expert")


# ==========================================
# LIVE AGENT TRACKING
# ==========================================

st.divider()
st.header("🤖 Live AI Agent Tracking")

st.write(
    "Monitor the execution and performance "
    "of your CareerPilot AI agents."
)

dashboard_placeholder = st.empty()
logs_placeholder = st.empty()


# ==========================================
# RENDER AGENT DASHBOARD
# ==========================================

def render_agent_dashboard():

    tracker = st.session_state.agent_tracker
    summary = get_agent_summary(tracker)

    agent_columns = st.columns(3)

    for index, (agent_name, agent) in enumerate(tracker.items()):

        with agent_columns[index]:

            with st.container(border=True):

                st.subheader(agent_name)

                if agent["status"] == "Completed":
                    st.success("✅ Completed")

                elif agent["status"] == "Running":
                    st.info("🔄 Running")

                elif agent["status"] == "Failed":
                    st.error("❌ Failed")

                else:
                    st.warning("⏳ Idle")

                st.progress(agent["progress"] / 100)

                st.caption(
                    f"Progress: {agent['progress']}%"
                )

                st.caption(
                    f"Duration: {agent['duration']} seconds"
                )

                if agent["start_time"]:
                    st.caption(
                        "Started: " +
                        datetime.fromtimestamp(
                            agent["start_time"]
                        ).strftime("%H:%M:%S")
                    )

                if agent["end_time"]:
                    st.caption(
                        "Finished: " +
                        datetime.fromtimestamp(
                            agent["end_time"]
                        ).strftime("%H:%M:%S")
                    )

                if agent["error"]:
                    st.error(agent["error"])

    st.divider()

    metric1, metric2, metric3, metric4 = st.columns(4)

    metric1.metric("Total Agents", summary["total"])
    metric2.metric("Completed", summary["completed"])
    metric3.metric("Running", summary["running"])
    metric4.metric("Failed", summary["failed"])


def refresh_agent_dashboard():

    with dashboard_placeholder.container():
        render_agent_dashboard()


# ==========================================
# EXECUTION LOGS
# ==========================================


def render_live_logs():

    with logs_placeholder.container():

        st.subheader("📋 Real-Time Agent Activity Logs")

        tracker = st.session_state.agent_tracker

        for agent_name, agent in tracker.items():

            with st.expander(
                f"🤖 {agent_name} — {agent['status']}",
                expanded=True
            ):

                if agent["logs"]:

                    for log in reversed(agent["logs"]):
                        st.text(
                            f"[{log['time']}] {log['message']}"
                        )

                else:
                    st.caption(
                        "Waiting for agent execution..."
                    )


def refresh_agent_logs():
    render_live_logs()


# ==========================================
# RUN TRACKED AGENT
# ==========================================

def run_tracked_agent(
    agent_name,
    function,
    progress_placeholder,
    *args
):

    tracker = st.session_state.agent_tracker

    try:

        # START
        start_agent(tracker, agent_name)

        refresh_agent_dashboard()
        refresh_agent_logs()

        progress_placeholder.progress(
            5,
            text=f"{agent_name}: Starting..."
        )

        # INITIALIZATION
        update_agent(
            tracker,
            agent_name,
            20,
            "Agent initialized successfully"
        )

        refresh_agent_dashboard()
        refresh_agent_logs()

        progress_placeholder.progress(
            20,
            text=f"{agent_name}: Initialized"
        )

        # PROCESSING
        update_agent(
            tracker,
            agent_name,
            40,
            "Analyzing input data"
        )

        refresh_agent_dashboard()
        refresh_agent_logs()

        progress_placeholder.progress(
            40,
            text=f"{agent_name}: Processing data"
        )

        # EXECUTE ACTUAL FUNCTION
        result = function(*args)
        refresh_agent_dashboard()
        refresh_agent_logs()

        # FINALIZING
        update_agent(
            tracker,
            agent_name,
            90,
            "Processing completed"
        )

        refresh_agent_dashboard()
        refresh_agent_logs()

        progress_placeholder.progress(
            90,
            text=f"{agent_name}: Finalizing"
        )

        # COMPLETE
        complete_agent(tracker, agent_name)

        progress_placeholder.progress(
            100,
            text=f"{agent_name}: Completed"
        )

        refresh_agent_dashboard()
        refresh_agent_logs()

        return result

    except Exception as error:

        fail_agent(
            tracker,
            agent_name,
            error
        )

        refresh_agent_dashboard()
        refresh_agent_logs()

        raise


# ==========================================
# ANALYZE MY CAREER
# ==========================================

st.divider()

if st.button(
    "🚀 Analyze My Career",
    type="primary",
    use_container_width=True
):

    if not name.strip():
        st.error("Please enter your name.")

    else:

        st.session_state.agent_tracker = initialize_tracker()
        st.session_state.analysis = None

        refresh_agent_dashboard()
        refresh_agent_logs()

        agent_names = list(
            st.session_state.agent_tracker.keys()
        )

        st.subheader("⚡ Agent Execution in Progress")

        progress_areas = {}

        for agent_name in agent_names:
            progress_areas[agent_name] = st.empty()

        
        try:

            # AGENT 1: CAREER MATCHING

            career_results = run_tracked_agent(
                agent_names[0],
                match_careers,
                progress_areas[agent_names[0]],
                student_skills,
                domain
            )

            if not career_results:
                raise ValueError(
                    "Career Matching Agent returned no career results."
                )

            best_career = career_results[0]

            # AGENT 2: SKILL GAP ANALYSIS

            skill_gaps = run_tracked_agent(
                agent_names[1],
                analyze_skill_gap,
                progress_areas[agent_names[1]],
                best_career["role"],
                student_skills
            )

            # AGENT 3: LEARNING ROADMAP

            roadmap = run_tracked_agent(
                agent_names[2],
                generate_learning_roadmap,
                progress_areas[agent_names[2]],
                skill_gaps,
                hours
            )

            # SAVE ANALYSIS

            st.session_state.analysis = {
                "name": name,
                "domain": domain,
                "year": year,
                "marks": marks,
                "hours": hours,
                "skills": student_skills,
                "careers": career_results,
                "best_career": best_career,
                "gaps": skill_gaps,
                "roadmap": roadmap
            }

            st.session_state.execution_history.append({
                "student": name,
                "career": best_career["role"],
                "completed_at": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "agents_completed": get_agent_summary(
                    st.session_state.agent_tracker
                )["completed"]
            })

            st.success(
                "🎉 All three agents completed successfully!"
            )

        except Exception as error:

            st.error(
                f"Agent execution failed: {error}"
            )



# ==========================================
# FINAL DASHBOARD
# ==========================================

refresh_agent_dashboard()
refresh_agent_logs()

# ==========================================
# AGENT PERFORMANCE ANALYTICS
# ==========================================

st.divider()

st.header("📈 Agent Performance Analytics")

tracker = st.session_state.agent_tracker

performance_data = []

for agent_name, agent in tracker.items():

    performance_data.append({
        "Agent": agent_name,
        "Duration (seconds)": agent["duration"],
        "Progress (%)": agent["progress"]
    })

performance_df = pd.DataFrame(performance_data)

st.dataframe(
    performance_df,
    use_container_width=True,
    hide_index=True
)

if not performance_df.empty:

    st.bar_chart(
        performance_df.set_index("Agent")[
            "Duration (seconds)"
        ]
    )


# ==========================================
# CAREER INTELLIGENCE REPORT
# ==========================================

if st.session_state.analysis:

    result = st.session_state.analysis

    st.divider()

    st.header("📊 Your Career Intelligence Report")

    st.subheader(
        f"Hello {result['name']}! "
        "Your best matching career is:"
    )

    st.title(
        f"🎯 {result['best_career']['role']}"
    )

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Career Match",
        f"{result['best_career']['match_score']}%"
    )

    metric2.metric(
        "Missing Skills",
        len(result["gaps"])
    )

    metric3.metric(
        "Weekly Study Hours",
        result["hours"]
    )

    # CAREER RANKINGS

    st.subheader("🏆 Career Rankings")

    career_df = pd.DataFrame(result["careers"])

    st.dataframe(
        career_df[
            ["role", "domain", "match_score"]
        ],
        use_container_width=True,
        hide_index=True
    )

    # SKILL GAPS

    st.subheader("📉 Your Skill Gaps")

    if result["gaps"]:

        gap_df = pd.DataFrame(result["gaps"])

        st.dataframe(
            gap_df[
                [
                    "skill",
                    "current_level",
                    "required_level",
                    "gap"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.success(
            "No missing skills in this career profile!"
        )

    # LEARNING ROADMAP

    st.subheader(
        "📚 Your Personalized Learning Roadmap"
    )

    for week in result["roadmap"]:

        with st.expander(
            f"Week {week['week']} — {week['skill']}"
        ):

            st.write(week["task"])

            st.write(
                f"Study hours: {week['hours']}"
            )

            st.markdown(
                f"[Free Learning Resource]({week['resource']})"
            )

    # CAREER EXPLANATION

    st.subheader("🧠 Why This Career?")

    st.write(
        f"Your strongest match is "
        f"{result['best_career']['role']} "
        "because your current skills align "
        "with its requirements."
    )


# ==========================================
# EXECUTION HISTORY
# ==========================================

st.divider()

st.header("📜 Agent Execution History")

if st.session_state.execution_history:

    history_df = pd.DataFrame(
        st.session_state.execution_history
    )

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "No agent execution history available yet."
    )


# ==========================================
# SIDEBAR AGENT MONITOR
# ==========================================

st.sidebar.divider()
st.sidebar.header("🤖 Agent Monitor")

sidebar_tracker = st.session_state.agent_tracker
sidebar_summary = get_agent_summary(sidebar_tracker)

st.sidebar.metric(
    "Agents Completed",
    f"{sidebar_summary['completed']}/{sidebar_summary['total']}"
)

st.sidebar.metric(
    "Agents Running",
    sidebar_summary["running"]
)

st.sidebar.metric(
    "Agents Failed",
    sidebar_summary["failed"]
)

for agent_name, agent in sidebar_tracker.items():

    st.sidebar.write(f"**{agent_name}**")

    st.sidebar.progress(
        agent["progress"] / 100
    )

    st.sidebar.caption(
        f"{agent['status']} | {agent['progress']}%"
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "CareerPilot AI | Agent Tracking | "
    "Local Intelligence Engine | Zero API Cost"
)
