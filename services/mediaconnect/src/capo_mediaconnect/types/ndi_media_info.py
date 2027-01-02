"""Generated from Smithy shape ``com.amazonaws.mediaconnect#NdiMediaInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_ndi_media_stream_info


class NdiMediaInfo(TypedDict, closed=True):
    streams: NotRequired[
        "capo_mediaconnect.types.__list_of_ndi_media_stream_info.__listOfNdiMediaStreamInfo"
    ]
    """<p> A list of the individual media streams that make up the NDI source. This includes details about each stream's codec, resolution, frame rate, audio channels, and other parameters. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NdiMediaInfo:
    out: NdiMediaInfo = {}  # type: ignore[typeddict-item]
    if data.get("streams") is not None:
        import capo_mediaconnect.types.__list_of_ndi_media_stream_info

        out["streams"] = (
            capo_mediaconnect.types.__list_of_ndi_media_stream_info._deserialize_json(
                data["streams"]
            )
        )
    return out
