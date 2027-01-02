"""Generated from Smithy shape ``com.amazonaws.wickr#UpdateBotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class UpdateBotResponse(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message indicating the result of the bot update operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateBotResponse:
    out: UpdateBotResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
