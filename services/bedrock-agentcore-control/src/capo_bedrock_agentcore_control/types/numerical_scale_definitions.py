"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#NumericalScaleDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.numerical_scale_definition

NumericalScaleDefinitions: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.numerical_scale_definition.NumericalScaleDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NumericalScaleDefinitions) -> list:
    import capo_bedrock_agentcore_control.types.numerical_scale_definition

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.numerical_scale_definition._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> NumericalScaleDefinitions:
    import capo_bedrock_agentcore_control.types.numerical_scale_definition

    out: NumericalScaleDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.numerical_scale_definition._deserialize_json(
                item
            )
        )
    return out
