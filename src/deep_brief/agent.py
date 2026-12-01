import os

from deepagents import create_deep_agent
from dotenv import load_dotenv
from datetime import datetime
from zoneinfo import ZoneInfo

load_dotenv()


def build_agent():
    """ Bare deep pagent with no custom tool - default harness. """
    return create_deep_agent(
        model=os.environ.get("DEEP_BRIEF_MODEL"),
        tools=[get_time],
    )



""" Basic tool to get time of a city. """
def get_time(city: str) -> str:
    """Get the current local time in a city.

    Args:
        city: timezone e.g. "Asia/Colombo" or "Europe/London".
    """
    try:
        return datetime.now(ZoneInfo(city)).strftime("%Y-%m-%d %H:%M %Z")
    except Exception as e:
        return f"Error: {e}"