"""Generated from Smithy shape ``com.amazonaws.finspace#ErrorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.error_details
    import capo_finspace.types.error_message


class ErrorInfo(TypedDict, closed=True):
    error_message: NotRequired["capo_finspace.types.error_message.ErrorMessage"]
    """<p>Specifies the error message that appears if a flow fails. </p>"""
    error_type: NotRequired["capo_finspace.types.error_details.ErrorDetails"]
    """<p>Specifies the type of error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorInfo:
    out: ErrorInfo = {}  # type: ignore[typeddict-item]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("errorType") is not None:
        import capo_finspace.types.error_details

        out["error_type"] = capo_finspace.types.error_details._deserialize_json(
            data["errorType"]
        )
    return out
