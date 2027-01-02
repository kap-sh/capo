"""Generated from Smithy shape ``com.amazonaws.mediaconvert#AllowedRenditionSize``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min32_max8192
    import capo_mediaconvert.types.required_flag


class AllowedRenditionSize(TypedDict, closed=True):
    height: NotRequired[
        "capo_mediaconvert.types.__integer_min32_max8192.__integerMin32Max8192"
    ]
    """Use Height to define the video resolution height, in pixels, for this rule."""
    required: NotRequired["capo_mediaconvert.types.required_flag.RequiredFlag"]
    """Set to ENABLED to force a rendition to be included."""
    width: NotRequired[
        "capo_mediaconvert.types.__integer_min32_max8192.__integerMin32Max8192"
    ]
    """Use Width to define the video resolution width, in pixels, for this rule."""


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedRenditionSize) -> dict:
    out: dict = {}
    if "height" in value:
        out["height"] = value["height"]
    if "required" in value:
        import capo_mediaconvert.types.required_flag

        out["required"] = capo_mediaconvert.types.required_flag._serialize_json(
            value["required"]
        )
    if "width" in value:
        out["width"] = value["width"]
    return out


def _deserialize_json(data: dict) -> AllowedRenditionSize:
    out: AllowedRenditionSize = {}  # type: ignore[typeddict-item]
    if data.get("height") is not None:
        out["height"] = data["height"]
    if data.get("required") is not None:
        import capo_mediaconvert.types.required_flag

        out["required"] = capo_mediaconvert.types.required_flag._deserialize_json(
            data["required"]
        )
    if data.get("width") is not None:
        out["width"] = data["width"]
    return out
