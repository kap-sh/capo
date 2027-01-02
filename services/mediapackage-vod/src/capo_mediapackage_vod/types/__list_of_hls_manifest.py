"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#__listOfHlsManifest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.hls_manifest

__listOfHlsManifest: TypeAlias = list[
    "capo_mediapackage_vod.types.hls_manifest.HlsManifest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfHlsManifest) -> list:
    import capo_mediapackage_vod.types.hls_manifest

    out: list = []
    for item in value:
        out.append(capo_mediapackage_vod.types.hls_manifest._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfHlsManifest:
    import capo_mediapackage_vod.types.hls_manifest

    out: __listOfHlsManifest = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackage_vod.types.hls_manifest._deserialize_json(item))
    return out
