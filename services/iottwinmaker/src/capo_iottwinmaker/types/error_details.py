"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.error_code
    import capo_iottwinmaker.types.error_message


class ErrorDetails(TypedDict, closed=True):
    code: NotRequired["capo_iottwinmaker.types.error_code.ErrorCode"]
    """<p>The error code.</p>"""
    message: NotRequired["capo_iottwinmaker.types.error_message.ErrorMessage"]
    """<p>The error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetails:
    out: ErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
