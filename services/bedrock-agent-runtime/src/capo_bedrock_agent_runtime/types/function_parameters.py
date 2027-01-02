"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FunctionParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.function_parameter

FunctionParameters: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.function_parameter.FunctionParameter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FunctionParameters:
    import capo_bedrock_agent_runtime.types.function_parameter

    out: FunctionParameters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.function_parameter._deserialize_json(item)
        )
    return out
