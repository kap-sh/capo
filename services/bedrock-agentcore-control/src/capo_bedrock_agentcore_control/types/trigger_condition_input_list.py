"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#TriggerConditionInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.trigger_condition_input

TriggerConditionInputList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.trigger_condition_input.TriggerConditionInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TriggerConditionInputList) -> list:
    import capo_bedrock_agentcore_control.types.trigger_condition_input

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.trigger_condition_input._serialize_json(
                item
            )
        )
    return out
