"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#TriggerCondition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.message_based_trigger
    import capo_bedrock_agentcore_control.types.time_based_trigger
    import capo_bedrock_agentcore_control.types.token_based_trigger


class TriggerConditionMessageBasedTriggerMember(TypedDict, closed=True):
    messageBasedTrigger: (
        "capo_bedrock_agentcore_control.types.message_based_trigger.MessageBasedTrigger"
    )


class TriggerConditionTokenBasedTriggerMember(TypedDict, closed=True):
    tokenBasedTrigger: (
        "capo_bedrock_agentcore_control.types.token_based_trigger.TokenBasedTrigger"
    )


class TriggerConditionTimeBasedTriggerMember(TypedDict, closed=True):
    timeBasedTrigger: (
        "capo_bedrock_agentcore_control.types.time_based_trigger.TimeBasedTrigger"
    )


TriggerCondition: TypeAlias = (
    TriggerConditionMessageBasedTriggerMember
    | TriggerConditionTokenBasedTriggerMember
    | TriggerConditionTimeBasedTriggerMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TriggerCondition:
    if data.get("messageBasedTrigger") is not None:
        import capo_bedrock_agentcore_control.types.message_based_trigger

        return {
            "messageBasedTrigger": capo_bedrock_agentcore_control.types.message_based_trigger._deserialize_json(
                data["messageBasedTrigger"]
            )
        }
    elif data.get("tokenBasedTrigger") is not None:
        import capo_bedrock_agentcore_control.types.token_based_trigger

        return {
            "tokenBasedTrigger": capo_bedrock_agentcore_control.types.token_based_trigger._deserialize_json(
                data["tokenBasedTrigger"]
            )
        }
    elif data.get("timeBasedTrigger") is not None:
        import capo_bedrock_agentcore_control.types.time_based_trigger

        return {
            "timeBasedTrigger": capo_bedrock_agentcore_control.types.time_based_trigger._deserialize_json(
                data["timeBasedTrigger"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TriggerCondition: no recognized variant key")
