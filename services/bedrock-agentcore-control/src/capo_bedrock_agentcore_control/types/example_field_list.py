"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ExampleFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.example_field

ExampleFieldList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.example_field.ExampleField"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExampleFieldList) -> list:
    import capo_bedrock_agentcore_control.types.example_field

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.example_field._serialize_json(item)
        )
    return out
