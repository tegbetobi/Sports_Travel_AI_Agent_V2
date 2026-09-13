import json
import time

from app.backend.api import (
    graph_app,
)

from app.core.graph import (
    app_call,
)

import uuid


# =========================================================
# Load evaluation dataset
# =========================================================

with open(
    "app/tests/evaluation/eval_dataset1.json",
    "r",
    encoding="utf-8"
) as file:

    evaluation_cases = json.load(
        file
    )


# =========================================================
# Required response fields
# =========================================================

REQUIRED_FIELDS = [
    "matches",
    "transport",
    "hotels",
    "stadium_tips",
    "itinerary",
]


# =========================================================
# Run evaluation
# =========================================================

results = []


for test_case in evaluation_cases:

    print(
        f"\nRunning: "
        f"{test_case['name']}"
    )


    request_id = str(
        uuid.uuid4()
    )


    prompt = f"""
Plan a football-focused trip.

Origin:
{test_case["origin"]}

Destinations:
{", ".join(test_case["destinations"])}

Start date:
{test_case["start_date"]}

End date:
{test_case["end_date"]}

Return valid JSON containing:

matches
transport
hotels
stadium_tips
itinerary
"""


    # -----------------------------------------------------
    # Measure latency
    # -----------------------------------------------------

    start_time = time.perf_counter()


    try:

        output, final_state = app_call(
            graph_app,
            prompt,
            request_id,
        )


        latency = (
            time.perf_counter()
            - start_time
        )


        # -------------------------------------------------
        # JSON validity
        # -------------------------------------------------

        try:

            response = json.loads(
                output
            )

            valid_json = True

        except json.JSONDecodeError:

            response = {}

            valid_json = False


        # -------------------------------------------------
        # Execution metrics
        # -------------------------------------------------

        iterations = final_state.get(
            "iteration_count",
            0
        )


        tool_calls = final_state.get(
            "tool_call_count",
            0
        )


        error = final_state.get(
            "error"
        )


        # -------------------------------------------------
        # Save result
        # -------------------------------------------------

        results.append({
            "test":
                test_case["name"],

            "valid_json":
                valid_json,

            "iterations":
                iterations,

            "tool_calls":
                tool_calls,

            "latency_seconds":
                round(latency, 2),

            "error":
                error,
        })


    except Exception as exc:

        results.append({
            "test":
                test_case["name"],

            "valid_json":
                False,

            "iterations":
                0,

            "tool_calls":
                0,

            "latency_seconds":
                0,

            "error":
                str(exc),
        })


# =========================================================
# Print results
# =========================================================

print(
    "\n\n========== EVALUATION RESULTS ==========\n"
)


for result in results:

    print(
        result
    )

successful_tests = sum(
    1
    for result in results
    if (
        result["valid_json"]
        and result["error"] is None
    )
)


total_tests = len(
    results
)


success_rate = (
    successful_tests
    / total_tests
    * 100
)


average_latency = (
    sum(
        result["latency_seconds"]
        for result in results
    )
    / total_tests
)


average_tool_calls = (
    sum(
        result["tool_calls"]
        for result in results
    )
    / total_tests
)


print(
    "\n========== SUMMARY =========="
)


print(
    f"Success rate: "
    f"{success_rate:.1f}%"
)


print(
    f"Average latency: "
    f"{average_latency:.2f}s"
)


print(
    f"Average tool calls: "
    f"{average_tool_calls:.2f}"
)