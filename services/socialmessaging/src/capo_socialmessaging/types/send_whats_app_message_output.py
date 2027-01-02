"""Generated from Smithy shape ``com.amazonaws.socialmessaging#SendWhatsAppMessageOutput``."""

from typing_extensions import NotRequired, TypedDict


class SendWhatsAppMessageOutput(TypedDict, closed=True):
    message_id: NotRequired["str"]
    """<p>The unique identifier of the message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendWhatsAppMessageOutput:
    out: SendWhatsAppMessageOutput = {}  # type: ignore[typeddict-item]
    if data.get("messageId") is not None:
        out["message_id"] = data["messageId"]
    return out
