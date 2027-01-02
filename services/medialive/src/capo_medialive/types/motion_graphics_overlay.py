"""Generated from Smithy shape ``com.amazonaws.medialive#MotionGraphicsOverlay``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__string_min1_max64


class MotionGraphicsOverlay(TypedDict, closed=True):
    name: NotRequired["capo_medialive.types.__string_min1_max64.__stringMin1Max64"]
    """A name for this overlay, unique within motionGraphicsOverlays. Schedule action overlays reference it by name."""
    video_description_names: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """The names of the video descriptions this overlay is composited onto."""


# --- restJson1 ser/de ---
def _serialize_json(value: MotionGraphicsOverlay) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "video_description_names" in value:
        import capo_medialive.types.__list_of__string

        out["videoDescriptionNames"] = (
            capo_medialive.types.__list_of__string._serialize_json(
                value["video_description_names"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MotionGraphicsOverlay:
    out: MotionGraphicsOverlay = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("videoDescriptionNames") is not None:
        import capo_medialive.types.__list_of__string

        out["video_description_names"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["videoDescriptionNames"]
            )
        )
    return out
