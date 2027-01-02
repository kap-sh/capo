"""Generated from Smithy shape ``com.amazonaws.quicksight#AgentStatus``."""

from typing import Literal, TypeAlias, cast

AgentStatus: TypeAlias = Literal[
    "ACTIVE",
    "UPDATING",
    "FAILED",
    "CREATING",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AgentStatus:
    return cast(AgentStatus, data)
