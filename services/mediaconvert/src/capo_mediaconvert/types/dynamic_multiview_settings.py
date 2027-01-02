"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DynamicMultiviewSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min0_max100
    import capo_mediaconvert.types.__list_of_rectangle
    import capo_mediaconvert.types.dynamic_multiview_settings_enabled


class DynamicMultiviewSettings(TypedDict, closed=True):
    border_width: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max100.__integerMin0Max100"
    ]
    """Width, in pixels, of the black border on this Dynamic Multiview output. Applies only when Enabled is ENABLED. Specify an even number from 0 to 100, or 0 for no border. Without regions, the border is drawn inside the edges of the picture. Use 0 for an output that will be shown inside another output, such as an ad in a squeeze-back box. With regions, on H.264 only, the border is a black band drawn just outside each region, on the region edges that are not at the edge of the picture; the regions and the rest of the picture keep their size. Use it on a full-frame ad, such as an L-band, that a downstream packager places around a program, to carry the outer half of the program's border, and set it per output to the border width of the program rendition of the same size. If you leave this blank, H.264 outputs without regions get an automatic border and other outputs get no border. Setting Border width or Position overrides the automatic border. You can't use a Border width other than 0 with Position, or with regions on an H.265 output. Outputs with Scaling behavior set to SMART_CROP ignore Border width and Position. On an H.264 output without regions, Border width 0 requires Entropy encoding set to CABAC, a Profile other than Baseline, and Softness set to 0."""
    enabled: NotRequired[
        "capo_mediaconvert.types.dynamic_multiview_settings_enabled.DynamicMultiviewSettingsEnabled"
    ]
    """Choose Enabled to encode this video output for Dynamic Multiview. With no regions, the whole frame is one view in the presentation. With regions, only those rectangles can be replaced. Keep the default value, Disabled, to leave Dynamic Multiview off; regions must then be empty and Border width blank. Dynamic Multiview outputs must be progressive and use a Dynamic sub-GOP of Static. MediaConvert also overrides some encoder settings on these outputs: Explicit weighted prediction for H.264, and Tree block size and MV temporal predictor for H.265."""
    regions: NotRequired[
        "capo_mediaconvert.types.__list_of_rectangle.__listOfRectangle"
    ]
    """Optional rectangles that a downstream packager can replace with other content, such as an ad. MediaConvert fills each region with black and encodes it independently of the rest of the frame. Leave empty to use the whole frame as one view. An H.264 output can have up to 8 regions. An H.265 output can have only 1 region. Each region must lie inside the picture and must not cover all of it. Set x, y, width and height to multiples of 16 for H.264, or 32 for H.265. With regions, the output resolution doesn't need to be a multiple of 16 or 32. For H.265, the region must be at least 256 pixels wide and 64 pixels tall. On each side, it must either touch the edge of the picture or leave at least 256 pixels to the left or right edge and 64 pixels to the top or bottom edge. On H.264, a Border width draws a black band that wide just outside each region, on the region edges that are not at the edge of the picture."""


# --- restJson1 ser/de ---
def _serialize_json(value: DynamicMultiviewSettings) -> dict:
    out: dict = {}
    if "border_width" in value:
        out["borderWidth"] = value["border_width"]
    if "enabled" in value:
        import capo_mediaconvert.types.dynamic_multiview_settings_enabled

        out["enabled"] = (
            capo_mediaconvert.types.dynamic_multiview_settings_enabled._serialize_json(
                value["enabled"]
            )
        )
    if "regions" in value:
        import capo_mediaconvert.types.__list_of_rectangle

        out["regions"] = capo_mediaconvert.types.__list_of_rectangle._serialize_json(
            value["regions"]
        )
    return out


def _deserialize_json(data: dict) -> DynamicMultiviewSettings:
    out: DynamicMultiviewSettings = {}  # type: ignore[typeddict-item]
    if data.get("borderWidth") is not None:
        out["border_width"] = data["borderWidth"]
    if data.get("enabled") is not None:
        import capo_mediaconvert.types.dynamic_multiview_settings_enabled

        out["enabled"] = (
            capo_mediaconvert.types.dynamic_multiview_settings_enabled._deserialize_json(
                data["enabled"]
            )
        )
    if data.get("regions") is not None:
        import capo_mediaconvert.types.__list_of_rectangle

        out["regions"] = capo_mediaconvert.types.__list_of_rectangle._deserialize_json(
            data["regions"]
        )
    return out
