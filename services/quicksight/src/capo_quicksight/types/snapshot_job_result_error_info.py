"""Generated from Smithy shape ``com.amazonaws.quicksight#SnapshotJobResultErrorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.string


class SnapshotJobResultErrorInfo(TypedDict, closed=True):
    error_message: NotRequired["capo_quicksight.types.string.String"]
    """<p>The error message.</p>"""
    error_type: NotRequired["capo_quicksight.types.string.String"]
    """<p>The error type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SnapshotJobResultErrorInfo:
    out: SnapshotJobResultErrorInfo = {}  # type: ignore[typeddict-item]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("ErrorType") is not None:
        out["error_type"] = data["ErrorType"]
    return out
