"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfThumbnailDetail``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.thumbnail_detail

__listOfThumbnailDetail: TypeAlias = list[
    "capo_medialive.types.thumbnail_detail.ThumbnailDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfThumbnailDetail:
    import capo_medialive.types.thumbnail_detail

    out: __listOfThumbnailDetail = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.thumbnail_detail._deserialize_json(item))
    return out
