"""Generated from Smithy shape ``com.amazonaws.quicksight#ComboChartDefaultSeriesSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.border_settings
    import capo_quicksight.types.decal_settings
    import capo_quicksight.types.line_chart_line_style_settings
    import capo_quicksight.types.line_chart_marker_style_settings


class ComboChartDefaultSeriesSettings(TypedDict, closed=True):
    line_style_settings: NotRequired[
        "capo_quicksight.types.line_chart_line_style_settings.LineChartLineStyleSettings"
    ]
    """<p>Line styles options for all line series in the visual.</p>"""
    marker_style_settings: NotRequired[
        "capo_quicksight.types.line_chart_marker_style_settings.LineChartMarkerStyleSettings"
    ]
    """<p>Marker styles options for all line series in the visual.</p>"""
    decal_settings: NotRequired["capo_quicksight.types.decal_settings.DecalSettings"]
    """<p>Decal settings for all series in the visual.</p>"""
    border_settings: NotRequired["capo_quicksight.types.border_settings.BorderSettings"]
    """<p>Border settings for all bar series in the visual.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComboChartDefaultSeriesSettings) -> dict:
    out: dict = {}
    if "line_style_settings" in value:
        import capo_quicksight.types.line_chart_line_style_settings

        out["LineStyleSettings"] = (
            capo_quicksight.types.line_chart_line_style_settings._serialize_json(
                value["line_style_settings"]
            )
        )
    if "marker_style_settings" in value:
        import capo_quicksight.types.line_chart_marker_style_settings

        out["MarkerStyleSettings"] = (
            capo_quicksight.types.line_chart_marker_style_settings._serialize_json(
                value["marker_style_settings"]
            )
        )
    if "decal_settings" in value:
        import capo_quicksight.types.decal_settings

        out["DecalSettings"] = capo_quicksight.types.decal_settings._serialize_json(
            value["decal_settings"]
        )
    if "border_settings" in value:
        import capo_quicksight.types.border_settings

        out["BorderSettings"] = capo_quicksight.types.border_settings._serialize_json(
            value["border_settings"]
        )
    return out


def _deserialize_json(data: dict) -> ComboChartDefaultSeriesSettings:
    out: ComboChartDefaultSeriesSettings = {}  # type: ignore[typeddict-item]
    if data.get("LineStyleSettings") is not None:
        import capo_quicksight.types.line_chart_line_style_settings

        out["line_style_settings"] = (
            capo_quicksight.types.line_chart_line_style_settings._deserialize_json(
                data["LineStyleSettings"]
            )
        )
    if data.get("MarkerStyleSettings") is not None:
        import capo_quicksight.types.line_chart_marker_style_settings

        out["marker_style_settings"] = (
            capo_quicksight.types.line_chart_marker_style_settings._deserialize_json(
                data["MarkerStyleSettings"]
            )
        )
    if data.get("DecalSettings") is not None:
        import capo_quicksight.types.decal_settings

        out["decal_settings"] = capo_quicksight.types.decal_settings._deserialize_json(
            data["DecalSettings"]
        )
    if data.get("BorderSettings") is not None:
        import capo_quicksight.types.border_settings

        out["border_settings"] = (
            capo_quicksight.types.border_settings._deserialize_json(
                data["BorderSettings"]
            )
        )
    return out
