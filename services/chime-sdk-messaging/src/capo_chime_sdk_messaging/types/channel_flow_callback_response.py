"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#ChannelFlowCallbackResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.callback_id_type
    import capo_chime_sdk_messaging.types.chime_arn


class ChannelFlowCallbackResponse(TypedDict, closed=True):
    channel_arn: NotRequired["capo_chime_sdk_messaging.types.chime_arn.ChimeArn"]
    """<p>The ARN of the channel.</p>"""
    callback_id: NotRequired[
        "capo_chime_sdk_messaging.types.callback_id_type.CallbackIdType"
    ]
    """<p>The call back ID passed in the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChannelFlowCallbackResponse:
    out: ChannelFlowCallbackResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChannelArn") is not None:
        out["channel_arn"] = data["ChannelArn"]
    if data.get("CallbackId") is not None:
        out["callback_id"] = data["CallbackId"]
    return out
