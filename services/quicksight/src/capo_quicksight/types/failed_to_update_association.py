"""Generated from Smithy shape ``com.amazonaws.quicksight#FailedToUpdateAssociation``."""

from typing_extensions import NotRequired, TypedDict


class FailedToUpdateAssociation(TypedDict, closed=True):
    arn: NotRequired["str"]
    """<p>The ARN that could not be added or removed.</p>"""
    error_message: NotRequired["str"]
    """<p>A description of the failure.</p>"""
    error_code: NotRequired["str"]
    """<p>The error code for the failure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailedToUpdateAssociation:
    out: FailedToUpdateAssociation = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    return out
