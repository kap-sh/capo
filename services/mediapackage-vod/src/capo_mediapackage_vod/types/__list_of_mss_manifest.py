"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#__listOfMssManifest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.mss_manifest

__listOfMssManifest: TypeAlias = list[
    "capo_mediapackage_vod.types.mss_manifest.MssManifest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfMssManifest) -> list:
    import capo_mediapackage_vod.types.mss_manifest

    out: list = []
    for item in value:
        out.append(capo_mediapackage_vod.types.mss_manifest._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfMssManifest:
    import capo_mediapackage_vod.types.mss_manifest

    out: __listOfMssManifest = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackage_vod.types.mss_manifest._deserialize_json(item))
    return out
