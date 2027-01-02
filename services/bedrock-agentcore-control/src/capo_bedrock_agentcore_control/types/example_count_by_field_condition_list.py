"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ExampleCountByFieldConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.example_count_by_field_condition

ExampleCountByFieldConditionList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.example_count_by_field_condition.ExampleCountByFieldCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExampleCountByFieldConditionList) -> list:
    import capo_bedrock_agentcore_control.types.example_count_by_field_condition

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.example_count_by_field_condition._serialize_json(
                item
            )
        )
    return out
