"""Generated from Smithy shape ``com.amazonaws.quicksight#LegendOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.font_configuration
    import capo_quicksight.types.label_options
    import capo_quicksight.types.legend_position
    import capo_quicksight.types.pixel_length
    import capo_quicksight.types.visibility


class LegendOptions(TypedDict, closed=True):
    visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>Determines whether or not the legend is visible.</p>"""
    title: NotRequired["capo_quicksight.types.label_options.LabelOptions"]
    """<p>The custom title for the legend.</p>"""
    position: NotRequired["capo_quicksight.types.legend_position.LegendPosition"]
    """<p>The positions for the legend. Choose one of the following options:</p> <ul> <li> <p> <code>AUTO</code> </p> </li> <li> <p> <code>RIGHT</code> </p> </li> <li> <p> <code>BOTTOM</code> </p> </li> <li> <p> <code>LEFT</code> </p> </li> </ul>"""
    width: NotRequired["capo_quicksight.types.pixel_length.PixelLength"]
    """<p>The width of the legend. If this value is omitted, a default width is used when rendering.</p>"""
    height: NotRequired["capo_quicksight.types.pixel_length.PixelLength"]
    """<p>The height of the legend. If this value is omitted, a default height is used when rendering.</p>"""
    value_font_configuration: NotRequired[
        "capo_quicksight.types.font_configuration.FontConfiguration"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: LegendOptions) -> dict:
    out: dict = {}
    if "visibility" in value:
        import capo_quicksight.types.visibility

        out["Visibility"] = capo_quicksight.types.visibility._serialize_json(
            value["visibility"]
        )
    if "title" in value:
        import capo_quicksight.types.label_options

        out["Title"] = capo_quicksight.types.label_options._serialize_json(
            value["title"]
        )
    if "position" in value:
        import capo_quicksight.types.legend_position

        out["Position"] = capo_quicksight.types.legend_position._serialize_json(
            value["position"]
        )
    if "width" in value:
        out["Width"] = value["width"]
    if "height" in value:
        out["Height"] = value["height"]
    if "value_font_configuration" in value:
        import capo_quicksight.types.font_configuration

        out["ValueFontConfiguration"] = (
            capo_quicksight.types.font_configuration._serialize_json(
                value["value_font_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> LegendOptions:
    out: LegendOptions = {}  # type: ignore[typeddict-item]
    if data.get("Visibility") is not None:
        import capo_quicksight.types.visibility

        out["visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["Visibility"]
        )
    if data.get("Title") is not None:
        import capo_quicksight.types.label_options

        out["title"] = capo_quicksight.types.label_options._deserialize_json(
            data["Title"]
        )
    if data.get("Position") is not None:
        import capo_quicksight.types.legend_position

        out["position"] = capo_quicksight.types.legend_position._deserialize_json(
            data["Position"]
        )
    if data.get("Width") is not None:
        out["width"] = data["Width"]
    if data.get("Height") is not None:
        out["height"] = data["Height"]
    if data.get("ValueFontConfiguration") is not None:
        import capo_quicksight.types.font_configuration

        out["value_font_configuration"] = (
            capo_quicksight.types.font_configuration._deserialize_json(
                data["ValueFontConfiguration"]
            )
        )
    return out
