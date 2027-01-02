"""Generated from Smithy shape ``com.amazonaws.medialive#ValidationError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class ValidationError(TypedDict, closed=True):
    element_path: NotRequired["capo_medialive.types.__string.__string"]
    """Path to the source of the error."""
    error_message: NotRequired["capo_medialive.types.__string.__string"]
    """The error message."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationError:
    out: ValidationError = {}  # type: ignore[typeddict-item]
    if data.get("elementPath") is not None:
        out["element_path"] = data["elementPath"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
