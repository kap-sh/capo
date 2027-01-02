"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#VideoAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.border_color
    import capo_chime_sdk_media_pipelines.types.border_thickness
    import capo_chime_sdk_media_pipelines.types.corner_radius
    import capo_chime_sdk_media_pipelines.types.highlight_color


class VideoAttribute(TypedDict, closed=True):
    corner_radius: NotRequired[
        "capo_chime_sdk_media_pipelines.types.corner_radius.CornerRadius"
    ]
    """<p>Sets the corner radius of all video tiles.</p>"""
    border_color: NotRequired[
        "capo_chime_sdk_media_pipelines.types.border_color.BorderColor"
    ]
    """<p>Defines the border color of all video tiles.</p>"""
    highlight_color: NotRequired[
        "capo_chime_sdk_media_pipelines.types.highlight_color.HighlightColor"
    ]
    """<p>Defines the highlight color for the active video tile.</p>"""
    border_thickness: NotRequired[
        "capo_chime_sdk_media_pipelines.types.border_thickness.BorderThickness"
    ]
    """<p>Defines the border thickness for all video tiles.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VideoAttribute) -> dict:
    out: dict = {}
    if "corner_radius" in value:
        out["CornerRadius"] = value["corner_radius"]
    if "border_color" in value:
        import capo_chime_sdk_media_pipelines.types.border_color

        out["BorderColor"] = (
            capo_chime_sdk_media_pipelines.types.border_color._serialize_json(
                value["border_color"]
            )
        )
    if "highlight_color" in value:
        import capo_chime_sdk_media_pipelines.types.highlight_color

        out["HighlightColor"] = (
            capo_chime_sdk_media_pipelines.types.highlight_color._serialize_json(
                value["highlight_color"]
            )
        )
    if "border_thickness" in value:
        out["BorderThickness"] = value["border_thickness"]
    return out


def _deserialize_json(data: dict) -> VideoAttribute:
    out: VideoAttribute = {}  # type: ignore[typeddict-item]
    if data.get("CornerRadius") is not None:
        out["corner_radius"] = data["CornerRadius"]
    if data.get("BorderColor") is not None:
        import capo_chime_sdk_media_pipelines.types.border_color

        out["border_color"] = (
            capo_chime_sdk_media_pipelines.types.border_color._deserialize_json(
                data["BorderColor"]
            )
        )
    if data.get("HighlightColor") is not None:
        import capo_chime_sdk_media_pipelines.types.highlight_color

        out["highlight_color"] = (
            capo_chime_sdk_media_pipelines.types.highlight_color._deserialize_json(
                data["HighlightColor"]
            )
        )
    if data.get("BorderThickness") is not None:
        out["border_thickness"] = data["BorderThickness"]
    return out
