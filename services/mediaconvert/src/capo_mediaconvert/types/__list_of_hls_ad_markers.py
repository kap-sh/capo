"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfHlsAdMarkers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.hls_ad_markers

__listOfHlsAdMarkers: TypeAlias = list[
    "capo_mediaconvert.types.hls_ad_markers.HlsAdMarkers"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfHlsAdMarkers) -> list:
    import capo_mediaconvert.types.hls_ad_markers

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.hls_ad_markers._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfHlsAdMarkers:
    import capo_mediaconvert.types.hls_ad_markers

    out: __listOfHlsAdMarkers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.hls_ad_markers._deserialize_json(item))
    return out
