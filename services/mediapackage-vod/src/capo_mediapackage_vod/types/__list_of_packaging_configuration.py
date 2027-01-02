"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#__listOfPackagingConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.packaging_configuration

__listOfPackagingConfiguration: TypeAlias = list[
    "capo_mediapackage_vod.types.packaging_configuration.PackagingConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfPackagingConfiguration:
    import capo_mediapackage_vod.types.packaging_configuration

    out: __listOfPackagingConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackage_vod.types.packaging_configuration._deserialize_json(item)
        )
    return out
