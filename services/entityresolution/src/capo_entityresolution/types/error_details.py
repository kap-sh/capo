"""Generated from Smithy shape ``com.amazonaws.entityresolution#ErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.error_message


class ErrorDetails(TypedDict, closed=True):
    error_message: NotRequired["capo_entityresolution.types.error_message.ErrorMessage"]
    """<p>The error message from the job, if there is one.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetails:
    out: ErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
