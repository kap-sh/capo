"""Generated from Smithy shape ``com.amazonaws.qbusiness#ErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.error_code
    import capo_qbusiness.types.error_message


class ErrorDetail(TypedDict, closed=True):
    error_message: NotRequired["capo_qbusiness.types.error_message.ErrorMessage"]
    """<p>The message explaining the Amazon Q Business request error.</p>"""
    error_code: NotRequired["capo_qbusiness.types.error_code.ErrorCode"]
    """<p>The code associated with the Amazon Q Business request error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetail:
    out: ErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("errorCode") is not None:
        import capo_qbusiness.types.error_code

        out["error_code"] = capo_qbusiness.types.error_code._deserialize_json(
            data["errorCode"]
        )
    return out
