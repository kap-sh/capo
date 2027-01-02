"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SelfManagedConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.invocation_configuration_input
    import capo_bedrock_agentcore_control.types.trigger_condition_input_list


class SelfManagedConfigurationInput(TypedDict, closed=True):
    trigger_conditions: NotRequired[
        "capo_bedrock_agentcore_control.types.trigger_condition_input_list.TriggerConditionInputList"
    ]
    """<p>A list of conditions that trigger memory processing.</p>"""
    invocation_configuration: "capo_bedrock_agentcore_control.types.invocation_configuration_input.InvocationConfigurationInput"
    """<p>Configuration to invoke a self-managed memory processing pipeline with.</p>"""
    historical_context_window_size: "int"
    """<p>Number of historical messages to include in processing context.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SelfManagedConfigurationInput) -> dict:
    out: dict = {}
    if "trigger_conditions" in value:
        import capo_bedrock_agentcore_control.types.trigger_condition_input_list

        out["triggerConditions"] = (
            capo_bedrock_agentcore_control.types.trigger_condition_input_list._serialize_json(
                value["trigger_conditions"]
            )
        )
    import capo_bedrock_agentcore_control.types.invocation_configuration_input

    out["invocationConfiguration"] = (
        capo_bedrock_agentcore_control.types.invocation_configuration_input._serialize_json(
            value["invocation_configuration"]
        )
    )
    out["historicalContextWindowSize"] = value.get("historical_context_window_size", 4)
    return out
