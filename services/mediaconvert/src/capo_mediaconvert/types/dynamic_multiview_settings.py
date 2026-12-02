"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DynamicMultiviewSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__list_of_rectangle
    import capo_mediaconvert.types.dynamic_multiview_settings_enabled


class DynamicMultiviewSettings(TypedDict, closed=True):
    enabled: NotRequired[
        "capo_mediaconvert.types.dynamic_multiview_settings_enabled.DynamicMultiviewSettingsEnabled"
    ]
    """Choose Enabled to encode this video output for Dynamic Multiview. With no regions, the whole frame is one view in the presentation. With regions, only those rectangles can be replaced. Keep the default value, Disabled, to leave Dynamic Multiview off; regions must then be empty. Dynamic Multiview outputs must be progressive and use a Dynamic sub-GOP of Static. MediaConvert also overrides some encoder settings on these outputs: Explicit weighted prediction for H.264, and Tree block size and MV temporal predictor for H.265."""
    regions: NotRequired[
        "capo_mediaconvert.types.__list_of_rectangle.__listOfRectangle"
    ]
    """Optional rectangles that a downstream packager can replace with other content, such as an ad. MediaConvert fills each region with black and encodes it independently of the rest of the frame. Leave empty to use the whole frame as one view. H.264 outputs support up to 8 regions; H.265 outputs support 1."""


# --- restJson1 ser/de ---
def serialize_json(value: DynamicMultiviewSettings) -> dict:
    out: dict = {}
    if "enabled" in value:
        import capo_mediaconvert.types.dynamic_multiview_settings_enabled

        out["enabled"] = (
            capo_mediaconvert.types.dynamic_multiview_settings_enabled.serialize_json(
                value["enabled"]
            )
        )
    if "regions" in value:
        import capo_mediaconvert.types.__list_of_rectangle

        out["regions"] = capo_mediaconvert.types.__list_of_rectangle.serialize_json(
            value["regions"]
        )
    return out


def deserialize_json(data: dict) -> DynamicMultiviewSettings:
    out: DynamicMultiviewSettings = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        import capo_mediaconvert.types.dynamic_multiview_settings_enabled

        out["enabled"] = (
            capo_mediaconvert.types.dynamic_multiview_settings_enabled.deserialize_json(
                data["enabled"]
            )
        )
    if data.get("regions") is not None:
        import capo_mediaconvert.types.__list_of_rectangle

        out["regions"] = capo_mediaconvert.types.__list_of_rectangle.deserialize_json(
            data["regions"]
        )
    return out
