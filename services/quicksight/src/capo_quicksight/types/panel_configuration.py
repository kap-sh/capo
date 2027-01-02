"""Generated from Smithy shape ``com.amazonaws.quicksight#PanelConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.hex_color_with_transparency
    import capo_quicksight.types.panel_border_style
    import capo_quicksight.types.panel_title_options
    import capo_quicksight.types.pixel_length
    import capo_quicksight.types.visibility


class PanelConfiguration(TypedDict, closed=True):
    title: NotRequired["capo_quicksight.types.panel_title_options.PanelTitleOptions"]
    """<p>Configures the title display within each small multiples panel.</p>"""
    border_visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>Determines whether or not each panel displays a border.</p>"""
    border_thickness: NotRequired["capo_quicksight.types.pixel_length.PixelLength"]
    """<p>Sets the line thickness of panel borders.</p>"""
    border_style: NotRequired[
        "capo_quicksight.types.panel_border_style.PanelBorderStyle"
    ]
    """<p>Sets the line style of panel borders.</p>"""
    border_color: NotRequired[
        "capo_quicksight.types.hex_color_with_transparency.HexColorWithTransparency"
    ]
    """<p>Sets the line color of panel borders.</p>"""
    gutter_visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>Determines whether or not negative space between sibling panels is rendered.</p>"""
    gutter_spacing: NotRequired["capo_quicksight.types.pixel_length.PixelLength"]
    """<p>Sets the total amount of negative space to display between sibling panels.</p>"""
    background_visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>Determines whether or not a background for each small multiples panel is rendered.</p>"""
    background_color: NotRequired[
        "capo_quicksight.types.hex_color_with_transparency.HexColorWithTransparency"
    ]
    """<p>Sets the background color for each panel.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PanelConfiguration) -> dict:
    out: dict = {}
    if "title" in value:
        import capo_quicksight.types.panel_title_options

        out["Title"] = capo_quicksight.types.panel_title_options._serialize_json(
            value["title"]
        )
    if "border_visibility" in value:
        import capo_quicksight.types.visibility

        out["BorderVisibility"] = capo_quicksight.types.visibility._serialize_json(
            value["border_visibility"]
        )
    if "border_thickness" in value:
        out["BorderThickness"] = value["border_thickness"]
    if "border_style" in value:
        import capo_quicksight.types.panel_border_style

        out["BorderStyle"] = capo_quicksight.types.panel_border_style._serialize_json(
            value["border_style"]
        )
    if "border_color" in value:
        out["BorderColor"] = value["border_color"]
    if "gutter_visibility" in value:
        import capo_quicksight.types.visibility

        out["GutterVisibility"] = capo_quicksight.types.visibility._serialize_json(
            value["gutter_visibility"]
        )
    if "gutter_spacing" in value:
        out["GutterSpacing"] = value["gutter_spacing"]
    if "background_visibility" in value:
        import capo_quicksight.types.visibility

        out["BackgroundVisibility"] = capo_quicksight.types.visibility._serialize_json(
            value["background_visibility"]
        )
    if "background_color" in value:
        out["BackgroundColor"] = value["background_color"]
    return out


def _deserialize_json(data: dict) -> PanelConfiguration:
    out: PanelConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Title") is not None:
        import capo_quicksight.types.panel_title_options

        out["title"] = capo_quicksight.types.panel_title_options._deserialize_json(
            data["Title"]
        )
    if data.get("BorderVisibility") is not None:
        import capo_quicksight.types.visibility

        out["border_visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["BorderVisibility"]
        )
    if data.get("BorderThickness") is not None:
        out["border_thickness"] = data["BorderThickness"]
    if data.get("BorderStyle") is not None:
        import capo_quicksight.types.panel_border_style

        out["border_style"] = (
            capo_quicksight.types.panel_border_style._deserialize_json(
                data["BorderStyle"]
            )
        )
    if data.get("BorderColor") is not None:
        out["border_color"] = data["BorderColor"]
    if data.get("GutterVisibility") is not None:
        import capo_quicksight.types.visibility

        out["gutter_visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["GutterVisibility"]
        )
    if data.get("GutterSpacing") is not None:
        out["gutter_spacing"] = data["GutterSpacing"]
    if data.get("BackgroundVisibility") is not None:
        import capo_quicksight.types.visibility

        out["background_visibility"] = (
            capo_quicksight.types.visibility._deserialize_json(
                data["BackgroundVisibility"]
            )
        )
    if data.get("BackgroundColor") is not None:
        out["background_color"] = data["BackgroundColor"]
    return out
