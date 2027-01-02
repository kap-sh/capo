"""Generated from Smithy shape ``com.amazonaws.osis#ValidationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.string


class ValidationMessage(TypedDict, closed=True):
    message: NotRequired["capo_osis.types.string.String"]
    """<p>The validation message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationMessage:
    out: ValidationMessage = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
