"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfNdiMediaStreamInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.ndi_media_stream_info

__listOfNdiMediaStreamInfo: TypeAlias = list[
    "capo_mediaconnect.types.ndi_media_stream_info.NdiMediaStreamInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfNdiMediaStreamInfo:
    import capo_mediaconnect.types.ndi_media_stream_info

    out: __listOfNdiMediaStreamInfo = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.ndi_media_stream_info._deserialize_json(item)
        )
    return out
