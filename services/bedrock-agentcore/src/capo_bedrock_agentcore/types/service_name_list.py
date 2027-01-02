"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ServiceNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.service_name

ServiceNameList: TypeAlias = list[
    "capo_bedrock_agentcore.types.service_name.ServiceName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ServiceNameList:
    return [item for item in data if item is not None]
