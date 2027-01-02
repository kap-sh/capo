"""Generated from Smithy shape ``com.amazonaws.mediaconvert#OutputDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer
    import capo_mediaconvert.types.video_detail


class OutputDetail(TypedDict, closed=True):
    duration_in_ms: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """Duration in milliseconds"""
    video_details: NotRequired["capo_mediaconvert.types.video_detail.VideoDetail"]
    """Contains details about the output's video stream"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OutputDetail:
    out: OutputDetail = {}  # type: ignore[typeddict-item]
    if data.get("durationInMs") is not None:
        out["duration_in_ms"] = data["durationInMs"]
    if data.get("videoDetails") is not None:
        import capo_mediaconvert.types.video_detail

        out["video_details"] = capo_mediaconvert.types.video_detail._deserialize_json(
            data["videoDetails"]
        )
    return out
