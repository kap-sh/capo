"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.error_message


class ErrorDetail(TypedDict, closed=True):
    error_message: NotRequired["capo_resiliencehub.types.error_message.ErrorMessage"]
    """<p>Provides additional information about the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetail:
    out: ErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
