"""Generated from Smithy shape ``com.amazonaws.greengrass#ErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class ErrorDetail(TypedDict, closed=True):
    detailed_error_code: NotRequired["capo_greengrass.types.__string.__string"]
    """A detailed error code."""
    detailed_error_message: NotRequired["capo_greengrass.types.__string.__string"]
    """A detailed error message."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetail:
    out: ErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("DetailedErrorCode") is not None:
        out["detailed_error_code"] = data["DetailedErrorCode"]
    if data.get("DetailedErrorMessage") is not None:
        out["detailed_error_message"] = data["DetailedErrorMessage"]
    return out
