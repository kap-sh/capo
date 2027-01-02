"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SendTextMessageResult``."""

from typing_extensions import NotRequired, TypedDict


class SendTextMessageResult(TypedDict, closed=True):
    message_id: NotRequired["str"]
    """<p>The unique identifier for the message.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SendTextMessageResult:
    out: SendTextMessageResult = {}  # type: ignore[typeddict-item]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    return out
