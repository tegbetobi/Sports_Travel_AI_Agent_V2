from typing import (TypedDict,Sequence,Annotated,Optional)
import operator
from langchain_core.messages import BaseMessage


class AgentState(TypedDict):
    # Stores the full conversation: system messages, user messages, AI messages, tool messages
    messages: Annotated[Sequence[BaseMessage],operator.add]

    request_id: str  # Unique identifier for each graph execution

    iteration_count: int # Number of LLM-agent executions

    tool_call_count: int  # Number of tool calls requested

    error: Optional[str]  # Stores an error if one occurs