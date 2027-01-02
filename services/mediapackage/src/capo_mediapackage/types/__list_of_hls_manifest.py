"""Generated from Smithy shape ``com.amazonaws.mediapackage#__listOfHlsManifest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage.types.hls_manifest

__listOfHlsManifest: TypeAlias = list[
    "capo_mediapackage.types.hls_manifest.HlsManifest"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfHlsManifest:
    import capo_mediapackage.types.hls_manifest

    out: __listOfHlsManifest = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackage.types.hls_manifest._deserialize_json(item))
    return out
