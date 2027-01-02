"""Generated from Smithy shape ``com.amazonaws.tnb#ErrorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.error_cause
    import capo_tnb.types.error_details


class ErrorInfo(TypedDict, closed=True):
    cause: NotRequired["capo_tnb.types.error_cause.ErrorCause"]
    """<p>Error cause.</p>"""
    details: NotRequired["capo_tnb.types.error_details.ErrorDetails"]
    """<p>Error details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorInfo:
    out: ErrorInfo = {}  # type: ignore[typeddict-item]
    if data.get("cause") is not None:
        out["cause"] = data["cause"]
    if data.get("details") is not None:
        out["details"] = data["details"]
    return out
