"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ApiParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.api_parameter

ApiParameters: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.api_parameter.ApiParameter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiParameters:
    import capo_bedrock_agent_runtime.types.api_parameter

    out: ApiParameters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.api_parameter._deserialize_json(item)
        )
    return out
