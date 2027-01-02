"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoice#SendVoiceMessageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice.types.string


class SendVoiceMessageResponse(TypedDict, closed=True):
    message_id: NotRequired["capo_pinpoint_sms_voice.types.string.String"]
    """A unique identifier for the voice message."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendVoiceMessageResponse:
    out: SendVoiceMessageResponse = {}  # type: ignore[typeddict-item]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    return out
