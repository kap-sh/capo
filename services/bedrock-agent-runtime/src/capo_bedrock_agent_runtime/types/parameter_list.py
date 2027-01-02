"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.parameter

ParameterList: TypeAlias = list["capo_bedrock_agent_runtime.types.parameter.Parameter"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ParameterList:
    import capo_bedrock_agent_runtime.types.parameter

    out: ParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agent_runtime.types.parameter._deserialize_json(item))
    return out
