"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfThumbnail``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.thumbnail

__listOfThumbnail: TypeAlias = list["capo_medialive.types.thumbnail.Thumbnail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfThumbnail:
    import capo_medialive.types.thumbnail

    out: __listOfThumbnail = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.thumbnail._deserialize_json(item))
    return out
