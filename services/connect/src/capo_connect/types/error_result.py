"""Generated from Smithy shape ``com.amazonaws.connect#ErrorResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.string


class ErrorResult(TypedDict, closed=True):
    error_code: NotRequired["capo_connect.types.string.String"]
    """<p>The error code.</p>"""
    error_message: NotRequired["capo_connect.types.string.String"]
    """<p>The corresponding error message for the error code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorResult:
    out: ErrorResult = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
