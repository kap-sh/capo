"""Generated from Smithy shape ``com.amazonaws.voiceid#FailureDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.integer
    import capo_voice_id.types.string


class FailureDetails(TypedDict, closed=True):
    status_code: NotRequired["capo_voice_id.types.integer.Integer"]
    """<p>An HTTP status code representing the nature of the error.</p>"""
    message: NotRequired["capo_voice_id.types.string.String"]
    """<p>A description of the error that caused the batch job failure.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> FailureDetails:
    out: FailureDetails = {}  # type: ignore[typeddict-item]
    if data.get("StatusCode") is not None:
        out["status_code"] = data["StatusCode"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
