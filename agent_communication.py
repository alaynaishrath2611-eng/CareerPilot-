
from datetime import datetime


def initialize_communication():

    return []


def send_agent_message(
    communication_log,
    sender,
    receiver,
    message,
    data=None
):

    communication = {

        "time": datetime.now().strftime(
            "%H:%M:%S"
        ),

        "sender": sender,

        "receiver": receiver,

        "message": message,

        "data": data if data is not None else {}

    }

    communication_log.append(communication)

    return communication


def get_communication_history(communication_log):

    return communication_log


def clear_communication_history(communication_log):

    communication_log.clear()


def get_communication_summary(communication_log):

    return {
        "total_messages": len(communication_log),

        "agents_involved": len(
            set(
                item["sender"]
                for item in communication_log
            ).union(
                item["receiver"]
                for item in communication_log
            )
        )
    }
