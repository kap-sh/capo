"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfHlsAdditionalManifest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.hls_additional_manifest

__listOfHlsAdditionalManifest: TypeAlias = list[
    "capo_mediaconvert.types.hls_additional_manifest.HlsAdditionalManifest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfHlsAdditionalManifest) -> list:
    import capo_mediaconvert.types.hls_additional_manifest

    out: list = []
    for item in value:
        out.append(
            capo_mediaconvert.types.hls_additional_manifest._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfHlsAdditionalManifest:
    import capo_mediaconvert.types.hls_additional_manifest

    out: __listOfHlsAdditionalManifest = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.hls_additional_manifest._deserialize_json(item)
        )
    return out
