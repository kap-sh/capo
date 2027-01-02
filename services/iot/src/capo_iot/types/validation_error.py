"""Generated from Smithy shape ``com.amazonaws.iot#ValidationError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.error_message


class ValidationError(TypedDict, closed=True):
    error_message: NotRequired["capo_iot.types.error_message.ErrorMessage"]
    """<p>The description of an error found in the behaviors.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationError:
    out: ValidationError = {}  # type: ignore[typeddict-item]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
