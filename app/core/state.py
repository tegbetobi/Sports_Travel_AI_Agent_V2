from typing import (
    TypedDict,
    Sequence,
    Annotated,
    Optional,
)

import operator

from langchain_core.messages import BaseMessage


class AgentState(TypedDict):

    # Stores the full conversation:
    # system messages
    # user messages
    # AI messages
    # tool messages
    messages: Annotated[
        Sequence[BaseMessage],
        operator.add
    ]

    # Unique identifier for each graph execution
    request_id: str

    # Number of LLM-agent executions
    iteration_count: int

    # Number of tool calls requested
    tool_call_count: int

    # Stores an error if one occurs
    error: Optional[str]