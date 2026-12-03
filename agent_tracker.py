
import time
from datetime import datetime


AGENT_NAMES = [
    "Career Matching Agent",
    "Skill Gap Analysis Agent",
    "Learning Roadmap Agent"
]


def initialize_tracker():

    tracker = {}

    for name in AGENT_NAMES:

        tracker[name] = {
            "status": "Idle",
            "progress": 0,
            "start_time": None,
            "end_time": None,
            "duration": 0,
            "error": None,
            "logs": []
        }

    return tracker


def add_log(tracker, agent_name, message):

    agent = tracker[agent_name]

    agent["logs"].append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "message": message
    })


def start_agent(tracker, agent_name):

    agent = tracker[agent_name]

    agent["status"] = "Running"
    agent["progress"] = 5
    agent["start_time"] = time.time()
    agent["end_time"] = None
    agent["duration"] = 0
    agent["error"] = None

    add_log(
        tracker,
        agent_name,
        "Agent execution started."
    )


def update_agent(tracker, agent_name, progress, message):

    agent = tracker[agent_name]

    agent["progress"] = max(0, min(100, progress))
    agent["status"] = "Running"

    add_log(
        tracker,
        agent_name,
        message
    )


def complete_agent(tracker, agent_name):

    agent = tracker[agent_name]

    agent["status"] = "Completed"
    agent["progress"] = 100
    agent["end_time"] = time.time()

    if agent["start_time"]:

        agent["duration"] = round(
            agent["end_time"] - agent["start_time"],
            2
        )

    add_log(
        tracker,
        agent_name,
        "Agent successfully completed."
    )


def fail_agent(tracker, agent_name, error):

    agent = tracker[agent_name]

    agent["status"] = "Failed"
    agent["end_time"] = time.time()
    agent["error"] = str(error)

    if agent["start_time"]:

        agent["duration"] = round(
            agent["end_time"] - agent["start_time"],
            2
        )

    add_log(
        tracker,
        agent_name,
        f"Agent failed: {error}"
    )


def get_agent_summary(tracker):

    return {
        "total": len(tracker),

        "completed": sum(
            1 for agent in tracker.values()
            if agent["status"] == "Completed"
        ),

        "running": sum(
            1 for agent in tracker.values()
            if agent["status"] == "Running"
        ),

        "failed": sum(
            1 for agent in tracker.values()
            if agent["status"] == "Failed"
        )
    }
