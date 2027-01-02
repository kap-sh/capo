"""Generated from Smithy shape ``com.amazonaws.pinpoint#SendMessagesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.message_request


class SendMessagesRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    message_request: NotRequired["capo_pinpoint.types.message_request.MessageRequest"]


# --- restJson1 ser/de ---
def _serialize_json(value: SendMessagesRequest) -> dict:
    out: dict = {}
    if "message_request" in value:
        import capo_pinpoint.types.message_request

        out["MessageRequest"] = capo_pinpoint.types.message_request._serialize_json(
            value["message_request"]
        )
    return out
