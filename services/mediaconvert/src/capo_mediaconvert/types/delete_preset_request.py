"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DeletePresetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string


class DeletePresetRequest(TypedDict, closed=True):
    name: "capo_mediaconvert.types.__string.__string"
    """The name of the preset to be deleted."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeletePresetRequest) -> dict:
    out: dict = {}
    return out
