from datetime import date
import time

from langchain.tools import tool
from langchain_tavily import TavilySearch
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
    RetryError,
)

from app.common.logger import get_logger
logger = get_logger(__name__)

# =========================================================
# Tavily configuration
# =========================================================

tavily = TavilySearch(
    max_results=3
)


# =========================================================
# Retry configuration
# =========================================================

MAX_RETRIES = 3


# =========================================================
# Reliable Tavily wrapper

@retry(
    stop=stop_after_attempt(MAX_RETRIES),

    wait=wait_exponential(
        multiplier=1,
        min=1,
        max=4,
    ),

    retry=retry_if_exception_type(Exception),

    reraise=True,
)
def run_tavily_search(query: str):
    """
    Executes Tavily search with bounded retries.

    If Tavily temporarily fails, the call will be retried
    using exponential backoff.

    Maximum attempts: 3
    Approximate waits: 1s -> 2s -> 4s
    """

    return tavily.run(query)


# =========================================================
# Helper function
# =========================================================

def safe_tavily_search(query: str):
    """
    Wrapper around Tavily that provides:

    - execution timing
    - retries
    - controlled error output

    Tools should call this function instead of
    calling tavily.run() directly.
    """

    start_time = time.perf_counter()

    try:

        result = run_tavily_search(
            query
        )

        elapsed = (
            time.perf_counter()
            - start_time
        )

        logger.info(
            f"[TOOL SUCCESS] "
            f"latency={elapsed:.2f}s "
            f"query={query[:80]}"
        )

        return result


    except Exception as exc:

        elapsed = (
            time.perf_counter()
            - start_time
        )

        logger.error(
            f"[TOOL FAILURE] "
            f"latency={elapsed:.2f}s "
            f"error={str(exc)}"
        )

        return {
            "status": "error",
            "message": (
                "The external search service "
                "is temporarily unavailable."
            ),
            "error": str(exc),
        }


# =========================================================
# General web search
# =========================================================

@tool
def web_search_tool(
    query: str
):
    """
    Search the web for sports events,
    stadium information, or travel tips.
    """

    return safe_tavily_search(
        query
    )


# =========================================================
# Football event search
# =========================================================

@tool
def search_football_events_tool(
    city: str,
    date_range: str,
):
    """
    Finds football matches in a given city
    and date range.
    """

    query = (
        f"football matches in {city} "
        f"during {date_range}"
    )

    return safe_tavily_search(
        query
    )


# =========================================================
# Stadium information
# =========================================================

@tool
def get_stadium_info_tool(
    stadium_or_city: str
):
    """
    Retrieves stadium information,
    transport options and match-day tips.
    """

    query = (
        f"{stadium_or_city} football stadium "
        f"transport train metro "
        f"nearby attractions"
    )

    return safe_tavily_search(
        query
    )


# =========================================================
# Transport search
# =========================================================

@tool
def search_train_schedule_tool(
    origin_city: str,
    destination_city: str,
    arrival_time: str,
):
    """
    Searches for train or bus options
    between two cities.
    """

    query = (
        f"Train or bus schedule from "
        f"{origin_city} to "
        f"{destination_city} "
        f"so I arrive by {arrival_time}. "
        f"Include departure time, duration, "
        f"and arrival time."
    )

    return safe_tavily_search(
        query
    )


# =========================================================
# Current date tool
# =========================================================

@tool
def get_current_date_tool():
    """
    Returns the current date in YYYY-MM-DD format.

    This tool does not use an external API,
    so retries are unnecessary.
    """

    return date.today().isoformat()