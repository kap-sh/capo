"""Generated from Smithy shape ``com.amazonaws.quicksight#Typography``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.control_title_font_configuration
    import capo_quicksight.types.font_configuration
    import capo_quicksight.types.font_list
    import capo_quicksight.types.visual_subtitle_font_configuration
    import capo_quicksight.types.visual_title_font_configuration


class Typography(TypedDict, closed=True):
    font_families: NotRequired["capo_quicksight.types.font_list.FontList"]
    """<p>Determines the list of font families.</p>"""
    axis_title_font_configuration: NotRequired[
        "capo_quicksight.types.font_configuration.FontConfiguration"
    ]
    axis_label_font_configuration: NotRequired[
        "capo_quicksight.types.font_configuration.FontConfiguration"
    ]
    legend_title_font_configuration: NotRequired[
        "capo_quicksight.types.font_configuration.FontConfiguration"
    ]
    legend_value_font_configuration: NotRequired[
        "capo_quicksight.types.font_configuration.FontConfiguration"
    ]
    data_label_font_configuration: NotRequired[
        "capo_quicksight.types.font_configuration.FontConfiguration"
    ]
    visual_title_font_configuration: NotRequired[
        "capo_quicksight.types.visual_title_font_configuration.VisualTitleFontConfiguration"
    ]
    """<p>Configures the display properties of the visual title.</p>"""
    visual_subtitle_font_configuration: NotRequired[
        "capo_quicksight.types.visual_subtitle_font_configuration.VisualSubtitleFontConfiguration"
    ]
    """<p>Configures the display properties of the visual sub-title.</p>"""
    control_title_font_configuration: NotRequired[
        "capo_quicksight.types.control_title_font_configuration.ControlTitleFontConfiguration"
    ]
    """<p>Configures the display properties of the control title.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Typography) -> dict:
    out: dict = {}
    if "font_families" in value:
        import capo_quicksight.types.font_list

        out["FontFamilies"] = capo_quicksight.types.font_list._serialize_json(
            value["font_families"]
        )
    if "axis_title_font_configuration" in value:
        import capo_quicksight.types.font_configuration

        out["AxisTitleFontConfiguration"] = (
            capo_quicksight.types.font_configuration._serialize_json(
                value["axis_title_font_configuration"]
            )
        )
    if "axis_label_font_configuration" in value:
        import capo_quicksight.types.font_configuration

        out["AxisLabelFontConfiguration"] = (
            capo_quicksight.types.font_configuration._serialize_json(
                value["axis_label_font_configuration"]
            )
        )
    if "legend_title_font_configuration" in value:
        import capo_quicksight.types.font_configuration

        out["LegendTitleFontConfiguration"] = (
            capo_quicksight.types.font_configuration._serialize_json(
                value["legend_title_font_configuration"]
            )
        )
    if "legend_value_font_configuration" in value:
        import capo_quicksight.types.font_configuration

        out["LegendValueFontConfiguration"] = (
            capo_quicksight.types.font_configuration._serialize_json(
                value["legend_value_font_configuration"]
            )
        )
    if "data_label_font_configuration" in value:
        import capo_quicksight.types.font_configuration

        out["DataLabelFontConfiguration"] = (
            capo_quicksight.types.font_configuration._serialize_json(
                value["data_label_font_configuration"]
            )
        )
    if "visual_title_font_configuration" in value:
        import capo_quicksight.types.visual_title_font_configuration

        out["VisualTitleFontConfiguration"] = (
            capo_quicksight.types.visual_title_font_configuration._serialize_json(
                value["visual_title_font_configuration"]
            )
        )
    if "visual_subtitle_font_configuration" in value:
        import capo_quicksight.types.visual_subtitle_font_configuration

        out["VisualSubtitleFontConfiguration"] = (
            capo_quicksight.types.visual_subtitle_font_configuration._serialize_json(
                value["visual_subtitle_font_configuration"]
            )
        )
    if "control_title_font_configuration" in value:
        import capo_quicksight.types.control_title_font_configuration

        out["ControlTitleFontConfiguration"] = (
            capo_quicksight.types.control_title_font_configuration._serialize_json(
                value["control_title_font_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Typography:
    out: Typography = {}  # type: ignore[typeddict-item]
    if data.get("FontFamilies") is not None:
        import capo_quicksight.types.font_list

        out["font_families"] = capo_quicksight.types.font_list._deserialize_json(
            data["FontFamilies"]
        )
    if data.get("AxisTitleFontConfiguration") is not None:
        import capo_quicksight.types.font_configuration

        out["axis_title_font_configuration"] = (
            capo_quicksight.types.font_configuration._deserialize_json(
                data["AxisTitleFontConfiguration"]
            )
        )
    if data.get("AxisLabelFontConfiguration") is not None:
        import capo_quicksight.types.font_configuration

        out["axis_label_font_configuration"] = (
            capo_quicksight.types.font_configuration._deserialize_json(
                data["AxisLabelFontConfiguration"]
            )
        )
    if data.get("LegendTitleFontConfiguration") is not None:
        import capo_quicksight.types.font_configuration

        out["legend_title_font_configuration"] = (
            capo_quicksight.types.font_configuration._deserialize_json(
                data["LegendTitleFontConfiguration"]
            )
        )
    if data.get("LegendValueFontConfiguration") is not None:
        import capo_quicksight.types.font_configuration

        out["legend_value_font_configuration"] = (
            capo_quicksight.types.font_configuration._deserialize_json(
                data["LegendValueFontConfiguration"]
            )
        )
    if data.get("DataLabelFontConfiguration") is not None:
        import capo_quicksight.types.font_configuration

        out["data_label_font_configuration"] = (
            capo_quicksight.types.font_configuration._deserialize_json(
                data["DataLabelFontConfiguration"]
            )
        )
    if data.get("VisualTitleFontConfiguration") is not None:
        import capo_quicksight.types.visual_title_font_configuration

        out["visual_title_font_configuration"] = (
            capo_quicksight.types.visual_title_font_configuration._deserialize_json(
                data["VisualTitleFontConfiguration"]
            )
        )
    if data.get("VisualSubtitleFontConfiguration") is not None:
        import capo_quicksight.types.visual_subtitle_font_configuration

        out["visual_subtitle_font_configuration"] = (
            capo_quicksight.types.visual_subtitle_font_configuration._deserialize_json(
                data["VisualSubtitleFontConfiguration"]
            )
        )
    if data.get("ControlTitleFontConfiguration") is not None:
        import capo_quicksight.types.control_title_font_configuration

        out["control_title_font_configuration"] = (
            capo_quicksight.types.control_title_font_configuration._deserialize_json(
                data["ControlTitleFontConfiguration"]
            )
        )
    return out
