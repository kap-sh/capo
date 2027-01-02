"""Generated from Smithy shape ``com.amazonaws.mediaconvert#MinBottomRenditionSize``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min32_max8192


class MinBottomRenditionSize(TypedDict, closed=True):
    height: NotRequired[
        "capo_mediaconvert.types.__integer_min32_max8192.__integerMin32Max8192"
    ]
    """Use Height to define the video resolution height, in pixels, for this rule."""
    width: NotRequired[
        "capo_mediaconvert.types.__integer_min32_max8192.__integerMin32Max8192"
    ]
    """Use Width to define the video resolution width, in pixels, for this rule."""


# --- restJson1 ser/de ---
def _serialize_json(value: MinBottomRenditionSize) -> dict:
    out: dict = {}
    if "height" in value:
        out["height"] = value["height"]
    if "width" in value:
        out["width"] = value["width"]
    return out


def _deserialize_json(data: dict) -> MinBottomRenditionSize:
    out: MinBottomRenditionSize = {}  # type: ignore[typeddict-item]
    if data.get("height") is not None:
        out["height"] = data["height"]
    if data.get("width") is not None:
        out["width"] = data["width"]
    return out
