"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.parameter_detail
    import capo_bedrock_agent_runtime.types.parameter_name

ParameterMap: TypeAlias = dict[
    "capo_bedrock_agent_runtime.types.parameter_name.ParameterName",
    "capo_bedrock_agent_runtime.types.parameter_detail.ParameterDetail",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ParameterMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_bedrock_agent_runtime.types.parameter_detail

        out[key] = capo_bedrock_agent_runtime.types.parameter_detail._serialize_json(
            value
        )
    return out
