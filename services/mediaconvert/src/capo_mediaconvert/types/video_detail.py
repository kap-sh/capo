"""Generated from Smithy shape ``com.amazonaws.mediaconvert#VideoDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer


class VideoDetail(TypedDict, closed=True):
    height_in_px: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """Height in pixels for the output"""
    width_in_px: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """Width in pixels for the output"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VideoDetail:
    out: VideoDetail = {}  # type: ignore[typeddict-item]
    if data.get("heightInPx") is not None:
        out["height_in_px"] = data["heightInPx"]
    if data.get("widthInPx") is not None:
        out["width_in_px"] = data["widthInPx"]
    return out
