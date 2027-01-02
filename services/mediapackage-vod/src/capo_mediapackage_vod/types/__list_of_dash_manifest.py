"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#__listOfDashManifest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.dash_manifest

__listOfDashManifest: TypeAlias = list[
    "capo_mediapackage_vod.types.dash_manifest.DashManifest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfDashManifest) -> list:
    import capo_mediapackage_vod.types.dash_manifest

    out: list = []
    for item in value:
        out.append(capo_mediapackage_vod.types.dash_manifest._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfDashManifest:
    import capo_mediapackage_vod.types.dash_manifest

    out: __listOfDashManifest = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackage_vod.types.dash_manifest._deserialize_json(item))
    return out
