import json
import uuid
import time
from fastapi import (FastAPI,HTTPException,Response,status)
from pydantic import ValidationError

from app.common.logger import get_logger
logger = get_logger(__name__)


from app.backend.schemas import (TripRequest,TripPlanResponse)


from app.core.graph import (
    build_graph_one_tool,
    app_call,
)


from app.core.tools import (
    web_search_tool,
    search_football_events_tool,
    get_stadium_info_tool,
    search_train_schedule_tool,
    get_current_date_tool,
)


# =========================================================
# FastAPI application
# =========================================================

app = FastAPI(title="Sports Travel Planner API",version="2.0.0",description=("AI-powered football travel planning API."))


# =========================================================
# Tools
# =========================================================

tools = [web_search_tool,search_football_events_tool,get_stadium_info_tool,
         search_train_schedule_tool,get_current_date_tool,]


# Build once at application startup
graph_app = build_graph_one_tool(
    tools
)


# =========================================================
# Health endpoint
# =========================================================

@app.get(
    "/health",
    status_code=status.HTTP_200_OK,
)
def health_check():

    return {
        "status": "healthy"
    }


# =========================================================
# Travel planning endpoint
# =========================================================

@app.post("/plan",    response_model=TripPlanResponse,  status_code=status.HTTP_200_OK)
def plan_trip(request: TripRequest,response: Response):

    request_start = time.perf_counter()
    # Create request ID at API boundary

    request_id = str(
        uuid.uuid4()
    )

    logger.info(
        "request_started "
        f"request_id={request_id} "
        f"origin={request.origin} "
        f"destinations={request.destinations} "
        f"start_date={request.start_date} "
        f"end_date={request.end_date}"
    )


    # Return the ID as an HTTP response header
    response.headers[
        "X-Request-ID"
    ] = request_id


    # -----------------------------------------------------
    # Convert destinations into prompt text
    # -----------------------------------------------------

    dest_list = "\n- ".join(
        request.destinations
    )


    # -----------------------------------------------------
    # Convert Python dates to ISO strings
    # -----------------------------------------------------

    start_date = (
        request.start_date.isoformat()
    )

    end_date = (
        request.end_date.isoformat()
    )


    # -----------------------------------------------------
    # Expected output example
    # -----------------------------------------------------

    schema = {

        "matches": [
            {
                "city": "Munich",
                "date": start_date,
                "competition": "Bundesliga",
                "home_team": "Bayern Munich",
                "away_team": "Borussia Dortmund",
                "stadium": "Allianz Arena",
            }
        ],

        "transport": [
            {
                "from": request.origin,
                "to": "Munich",
                "mode": "train",
                "departure_time": "07:30",
                "arrival_time": "11:45",
                "duration": "4h 15m",
            }
        ],

        "hotels": [
            {
                "name": "Hotel XYZ",
                "city": "Munich",
                "distance_to_stadium": "1.2 km",
                "price_estimate": "€90/night",
            }
        ],

        "stadium_tips": [
            "Arrive 90 minutes early",
            "Use public transport to reach the stadium",
        ],

        "itinerary": [
            {
                "date": start_date,
                "plan": (
                    "Morning train → "
                    "hotel check-in → "
                    "match → dinner"
                ),
            }
        ],
    }


    # -----------------------------------------------------
    # Agent prompt
    # -----------------------------------------------------

    system_prompt = f"""
I am based in {request.origin}, Germany and want to plan a football-focused trip between
{start_date} and {end_date}.

Cities of interest:
- {dest_list}

Please:

1. Find football matches I could attend in those cities.

2. Identify the stadiums where the matches are played.

3. Suggest train or bus travel options from {request.origin}
   to the stadiums, including departure and arrival times.

4. Recommend affordable hotels near the stadiums.

5. Provide stadium transport tips.

6. Generate a simple travel itinerary.


You MUST return strictly valid JSON following this schema exactly:

{json.dumps(schema, indent=2)}

Do not include explanations or markdown.
Do not wrap JSON in code blocks.
"""


    # =====================================================
    # Execute agent
    # =====================================================

    try:

        output, final_state = app_call(
            graph_app,
            system_prompt,
            request_id,
        )


    except Exception as exc:

        logger.exception(
            "agent_execution_failed "
            f"request_id={request_id}"
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "message":
                    "Agent execution failed",
                "request_id":
                    request_id,
            },
        )

    logger.info(
                "agent_completed "
                f"request_id={request_id} "
                f"iterations={final_state.get('iteration_count')} "
                f"tool_calls={final_state.get('tool_call_count')} "
                f"error={final_state.get('error')}"
            )


    logger.info(
        "agent_execution "
        f"request_id={final_state.get('request_id')} "
        f"iterations={final_state.get('iteration_count')} "
        f"tool_calls={final_state.get('tool_call_count')} "
        f"error={final_state.get('error')}"
    )


    # =====================================================
    # Graph-level error
    # =====================================================

    if final_state.get("error"):

        # logger.error(
        #             "response_validation_failed "
        #             f"request_id={request_id} "
        #             f"errors={exc.errors()}"
        #         )
        

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail={
                "message":
                    "Agent execution failed",

                "request_id":
                    request_id,

                "error":
                    final_state.get("error"),
            },
        )


    # =====================================================
    # Parse LLM JSON
    # =====================================================

    try:

        response_data = json.loads(
            output
        )


    except json.JSONDecodeError:
        logger.error(
            "invalid_json_response "
            f"request_id={request_id}"
        )

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,

            detail={
                "message":
                    "Model returned invalid JSON",

                "request_id":
                    request_id,
            },
        )


    # =====================================================
    # Validate structure returned by LLM
    # =====================================================

    try:

        validated_response = (
            TripPlanResponse.model_validate(
                response_data
            )
        )


    except ValidationError as exc:

        logger.error(
            "response_validation_failed "
            f"request_id={request_id} "
            f"errors={exc.errors()}"
        )

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,

            detail={
                "message":
                    "Model returned an invalid response structure",

                "request_id":
                    request_id,

                "validation_errors":
                    exc.errors(),
            },
        )

        latency = (
        time.perf_counter()
        - request_start
    )

        logger.info(
        "request_completed "
        f"request_id={request_id} "
        f"status=success"
    )

    return validated_response  # Return validated result