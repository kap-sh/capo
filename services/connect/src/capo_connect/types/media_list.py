"""Generated from Smithy shape ``com.amazonaws.connect#MediaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.media_item

MediaList: TypeAlias = list["capo_connect.types.media_item.MediaItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MediaList:
    import capo_connect.types.media_item

    out: MediaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.media_item._deserialize_json(item))
    return out
