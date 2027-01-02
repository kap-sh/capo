"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#RestApiMethods``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.rest_api_method

RestApiMethods: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.rest_api_method.RestApiMethod"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RestApiMethods) -> list:
    import capo_bedrock_agentcore_control.types.rest_api_method

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.rest_api_method._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> RestApiMethods:
    import capo_bedrock_agentcore_control.types.rest_api_method

    out: RestApiMethods = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.rest_api_method._deserialize_json(item)
        )
    return out
