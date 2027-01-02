"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfPreset``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.preset

__listOfPreset: TypeAlias = list["capo_mediaconvert.types.preset.Preset"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfPreset:
    import capo_mediaconvert.types.preset

    out: __listOfPreset = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.preset._deserialize_json(item))
    return out
