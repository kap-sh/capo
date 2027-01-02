"""Generated from Smithy shape ``com.amazonaws.deadline#ValidationExceptionField``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.string


class ValidationExceptionField(TypedDict, closed=True):
    name: "capo_deadline.types.string.String"
    """The name of the validation exception."""
    message: "capo_deadline.types.string.String"
    """The error message for the validation exception."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationExceptionField:
    out: ValidationExceptionField = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
