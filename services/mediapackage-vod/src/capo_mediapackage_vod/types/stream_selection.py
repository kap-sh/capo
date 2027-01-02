"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#StreamSelection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__integer
    import capo_mediapackage_vod.types.stream_order


class StreamSelection(TypedDict, closed=True):
    max_video_bits_per_second: NotRequired[
        "capo_mediapackage_vod.types.__integer.__integer"
    ]
    """The maximum video bitrate (bps) to include in output."""
    min_video_bits_per_second: NotRequired[
        "capo_mediapackage_vod.types.__integer.__integer"
    ]
    """The minimum video bitrate (bps) to include in output."""
    stream_order: NotRequired["capo_mediapackage_vod.types.stream_order.StreamOrder"]
    """A directive that determines the order of streams in the output."""


# --- restJson1 ser/de ---
def _serialize_json(value: StreamSelection) -> dict:
    out: dict = {}
    if "max_video_bits_per_second" in value:
        out["maxVideoBitsPerSecond"] = value["max_video_bits_per_second"]
    if "min_video_bits_per_second" in value:
        out["minVideoBitsPerSecond"] = value["min_video_bits_per_second"]
    if "stream_order" in value:
        import capo_mediapackage_vod.types.stream_order

        out["streamOrder"] = capo_mediapackage_vod.types.stream_order._serialize_json(
            value["stream_order"]
        )
    return out


def _deserialize_json(data: dict) -> StreamSelection:
    out: StreamSelection = {}  # type: ignore[typeddict-item]
    if data.get("maxVideoBitsPerSecond") is not None:
        out["max_video_bits_per_second"] = data["maxVideoBitsPerSecond"]
    if data.get("minVideoBitsPerSecond") is not None:
        out["min_video_bits_per_second"] = data["minVideoBitsPerSecond"]
    if data.get("streamOrder") is not None:
        import capo_mediapackage_vod.types.stream_order

        out["stream_order"] = (
            capo_mediapackage_vod.types.stream_order._deserialize_json(
                data["streamOrder"]
            )
        )
    return out
