"""Generated from Smithy shape ``com.amazonaws.mediaconnect#FrameResolution``."""

from typing_extensions import NotRequired, TypedDict


class FrameResolution(TypedDict, closed=True):
    frame_height: NotRequired["int"]
    """<p> The number of pixels in the height of the video frame.</p>"""
    frame_width: NotRequired["int"]
    """<p> The number of pixels in the width of the video frame.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FrameResolution:
    out: FrameResolution = {}  # type: ignore[typeddict-item]
    if data.get("frameHeight") is not None:
        out["frame_height"] = data["frameHeight"]
    if data.get("frameWidth") is not None:
        out["frame_width"] = data["frameWidth"]
    return out
