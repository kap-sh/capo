"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SecurityGroupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.security_group_id

SecurityGroupIdList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.security_group_id.SecurityGroupId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroupIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SecurityGroupIdList:
    return [item for item in data if item is not None]
