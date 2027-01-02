"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SendMediaMessageResult``."""

from typing_extensions import NotRequired, TypedDict


class SendMediaMessageResult(TypedDict, closed=True):
    message_id: NotRequired["str"]
    """<p>The unique identifier for the message.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SendMediaMessageResult:
    out: SendMediaMessageResult = {}  # type: ignore[typeddict-item]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    return out
