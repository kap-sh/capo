"""Generated from Smithy shape ``com.amazonaws.pinpointemail#SendEmailResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.outbound_message_id


class SendEmailResponse(TypedDict, closed=True):
    message_id: NotRequired[
        "capo_pinpoint_email.types.outbound_message_id.OutboundMessageId"
    ]
    """<p>A unique identifier for the message that is generated when Amazon Pinpoint accepts the message.</p> <note> <p>It is possible for Amazon Pinpoint to accept a message without sending it. This can happen when the message you're trying to send has an attachment doesn't pass a virus check, or when you send a templated email that contains invalid personalization content, for example.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendEmailResponse:
    out: SendEmailResponse = {}  # type: ignore[typeddict-item]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    return out
