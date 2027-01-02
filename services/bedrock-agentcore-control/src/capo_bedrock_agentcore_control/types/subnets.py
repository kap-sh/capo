"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#Subnets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.subnet_id

Subnets: TypeAlias = list["capo_bedrock_agentcore_control.types.subnet_id.SubnetId"]


# --- restJson1 ser/de ---
def _serialize_json(value: Subnets) -> list:
    return list(value)


def _deserialize_json(data: list) -> Subnets:
    return [item for item in data if item is not None]
