"""Generated from Smithy shape ``com.amazonaws.chatbot#CustomActionArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chatbot.types.custom_action_arn

CustomActionArnList: TypeAlias = list[
    "capo_chatbot.types.custom_action_arn.CustomActionArn"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomActionArnList:
    return [item for item in data if item is not None]
