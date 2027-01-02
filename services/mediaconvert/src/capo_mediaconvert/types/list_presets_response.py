"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ListPresetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__list_of_preset
    import capo_mediaconvert.types.__string


class ListPresetsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Use this string to request the next batch of presets."""
    presets: NotRequired["capo_mediaconvert.types.__list_of_preset.__listOfPreset"]
    """List of presets"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPresetsResponse:
    out: ListPresetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("presets") is not None:
        import capo_mediaconvert.types.__list_of_preset

        out["presets"] = capo_mediaconvert.types.__list_of_preset._deserialize_json(
            data["presets"]
        )
    return out
