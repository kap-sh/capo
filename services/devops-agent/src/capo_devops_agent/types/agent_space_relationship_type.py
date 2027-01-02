"""Generated from Smithy shape ``com.amazonaws.devopsagent#AgentSpaceRelationshipType``."""

from typing import Literal, TypeAlias, cast

AgentSpaceRelationshipType: TypeAlias = Literal[
    "lead",
    "member",
    "dependency",
    "consumer",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentSpaceRelationshipType) -> str:
    return value


def _deserialize_json(data: str) -> AgentSpaceRelationshipType:
    return cast(AgentSpaceRelationshipType, data)
