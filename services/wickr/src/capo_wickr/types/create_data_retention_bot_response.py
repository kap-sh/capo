"""Generated from Smithy shape ``com.amazonaws.wickr#CreateDataRetentionBotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class CreateDataRetentionBotResponse(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message indicating that the data retention bot was successfully provisioned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDataRetentionBotResponse:
    out: CreateDataRetentionBotResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
