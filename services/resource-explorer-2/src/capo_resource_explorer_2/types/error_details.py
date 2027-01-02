"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ErrorDetails``."""

from typing_extensions import NotRequired, TypedDict


class ErrorDetails(TypedDict, closed=True):
    code: NotRequired["str"]
    """<p>The error code that identifies the type of error that occurred.</p>"""
    message: NotRequired["str"]
    """<p>A human-readable description of the error that occurred.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetails:
    out: ErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
