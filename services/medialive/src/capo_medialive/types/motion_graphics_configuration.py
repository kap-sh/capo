"""Generated from Smithy shape ``com.amazonaws.medialive#MotionGraphicsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_motion_graphics_overlay
    import capo_medialive.types.motion_graphics_insertion
    import capo_medialive.types.motion_graphics_settings


class MotionGraphicsConfiguration(TypedDict, closed=True):
    motion_graphics_insertion: NotRequired[
        "capo_medialive.types.motion_graphics_insertion.MotionGraphicsInsertion"
    ]
    motion_graphics_settings: NotRequired[
        "capo_medialive.types.motion_graphics_settings.MotionGraphicsSettings"
    ]
    """Motion Graphics Settings"""
    motion_graphics_overlays: NotRequired[
        "capo_medialive.types.__list_of_motion_graphics_overlay.__listOfMotionGraphicsOverlay"
    ]
    """Named overlays composited onto specific video descriptions (for example Starfish smart-crop renditions). Each overlay is driven independently by schedule actions that reference it by name, alongside the regular full-frame overlay."""


# --- restJson1 ser/de ---
def _serialize_json(value: MotionGraphicsConfiguration) -> dict:
    out: dict = {}
    if "motion_graphics_insertion" in value:
        import capo_medialive.types.motion_graphics_insertion

        out["motionGraphicsInsertion"] = (
            capo_medialive.types.motion_graphics_insertion._serialize_json(
                value["motion_graphics_insertion"]
            )
        )
    if "motion_graphics_settings" in value:
        import capo_medialive.types.motion_graphics_settings

        out["motionGraphicsSettings"] = (
            capo_medialive.types.motion_graphics_settings._serialize_json(
                value["motion_graphics_settings"]
            )
        )
    if "motion_graphics_overlays" in value:
        import capo_medialive.types.__list_of_motion_graphics_overlay

        out["motionGraphicsOverlays"] = (
            capo_medialive.types.__list_of_motion_graphics_overlay._serialize_json(
                value["motion_graphics_overlays"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MotionGraphicsConfiguration:
    out: MotionGraphicsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("motionGraphicsInsertion") is not None:
        import capo_medialive.types.motion_graphics_insertion

        out["motion_graphics_insertion"] = (
            capo_medialive.types.motion_graphics_insertion._deserialize_json(
                data["motionGraphicsInsertion"]
            )
        )
    if data.get("motionGraphicsSettings") is not None:
        import capo_medialive.types.motion_graphics_settings

        out["motion_graphics_settings"] = (
            capo_medialive.types.motion_graphics_settings._deserialize_json(
                data["motionGraphicsSettings"]
            )
        )
    if data.get("motionGraphicsOverlays") is not None:
        import capo_medialive.types.__list_of_motion_graphics_overlay

        out["motion_graphics_overlays"] = (
            capo_medialive.types.__list_of_motion_graphics_overlay._deserialize_json(
                data["motionGraphicsOverlays"]
            )
        )
    return out
