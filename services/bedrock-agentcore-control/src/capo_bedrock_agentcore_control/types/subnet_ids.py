"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.subnet_id

SubnetIds: TypeAlias = list["capo_bedrock_agentcore_control.types.subnet_id.SubnetId"]


# --- restJson1 ser/de ---
def _serialize_json(value: SubnetIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> SubnetIds:
    return [item for item in data if item is not None]
