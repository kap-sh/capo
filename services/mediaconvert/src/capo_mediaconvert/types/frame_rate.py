"""Generated from Smithy shape ``com.amazonaws.mediaconvert#FrameRate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer


class FrameRate(TypedDict, closed=True):
    denominator: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The denominator, or bottom number, in the fractional frame rate. For example, if your frame rate is 24000 / 1001 (23.976 frames per second), then the denominator would be 1001."""
    numerator: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The numerator, or top number, in the fractional frame rate. For example, if your frame rate is 24000 / 1001 (23.976 frames per second), then the numerator would be 24000."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FrameRate:
    out: FrameRate = {}  # type: ignore[typeddict-item]
    if data.get("denominator") is not None:
        out["denominator"] = data["denominator"]
    if data.get("numerator") is not None:
        out["numerator"] = data["numerator"]
    return out
