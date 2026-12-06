"""Generated from Smithy shape ``com.amazonaws.devopsagent#AgentSpaceRelationshipType``."""

from typing import Literal, TypeAlias, cast

AgentSpaceRelationshipType: TypeAlias = Literal[
    "lead",
    "member",
    "dependency",
    "consumer",
]


# --- restJson1 ser/de ---
def serialize_json(value: AgentSpaceRelationshipType) -> str:
    return value


def deserialize_json(data: str) -> AgentSpaceRelationshipType:
    return cast(AgentSpaceRelationshipType, data)
