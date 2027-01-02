"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#RemoveTargetsResultEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.error_code
    import capo_cloudwatch_events.types.error_message
    import capo_cloudwatch_events.types.target_id


class RemoveTargetsResultEntry(TypedDict, closed=True):
    target_id: NotRequired["capo_cloudwatch_events.types.target_id.TargetId"]
    """<p>The ID of the target.</p>"""
    error_code: NotRequired["capo_cloudwatch_events.types.error_code.ErrorCode"]
    """<p>The error code that indicates why the target removal failed. If the value is <code>ConcurrentModificationException</code>, too many requests were made at the same time.</p>"""
    error_message: NotRequired[
        "capo_cloudwatch_events.types.error_message.ErrorMessage"
    ]
    """<p>The error message that explains why the target removal failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RemoveTargetsResultEntry:
    out: RemoveTargetsResultEntry = {}  # type: ignore[typeddict-item]
    if data.get("TargetId") is not None:
        out["target_id"] = data["TargetId"]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
