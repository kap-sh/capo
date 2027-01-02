"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AgentCollaboration``."""

from typing import Literal, TypeAlias, cast

AgentCollaboration: TypeAlias = Literal[
    "SUPERVISOR",
    "SUPERVISOR_ROUTER",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentCollaboration) -> str:
    return value


def _deserialize_json(data: str) -> AgentCollaboration:
    return cast(AgentCollaboration, data)
