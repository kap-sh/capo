"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#__listOfPackagingGroup``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.packaging_group

__listOfPackagingGroup: TypeAlias = list[
    "capo_mediapackage_vod.types.packaging_group.PackagingGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfPackagingGroup:
    import capo_mediapackage_vod.types.packaging_group

    out: __listOfPackagingGroup = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackage_vod.types.packaging_group._deserialize_json(item))
    return out
