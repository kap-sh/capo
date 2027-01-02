"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SecurityGroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.security_group_identifier

SecurityGroupIds: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.security_group_identifier.SecurityGroupIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroupIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> SecurityGroupIds:
    return [item for item in data if item is not None]
