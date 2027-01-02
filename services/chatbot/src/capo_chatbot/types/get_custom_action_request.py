"""Generated from Smithy shape ``com.amazonaws.chatbot#GetCustomActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chatbot.types.custom_action_arn


class GetCustomActionRequest(TypedDict, closed=True):
    custom_action_arn: "capo_chatbot.types.custom_action_arn.CustomActionArn"
    """<p>Returns the fully defined Amazon Resource Name (ARN) of the custom action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCustomActionRequest) -> dict:
    out: dict = {}
    out["CustomActionArn"] = value["custom_action_arn"]
    return out
