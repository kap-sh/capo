"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#AgentParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.agent_parameter_field

AgentParameters: TypeAlias = dict[
    "capo_codeguruprofiler.types.agent_parameter_field.AgentParameterField", "str"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgentParameters:
    out: AgentParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
