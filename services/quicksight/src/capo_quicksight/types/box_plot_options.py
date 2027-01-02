"""Generated from Smithy shape ``com.amazonaws.quicksight#BoxPlotOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.box_plot_style_options
    import capo_quicksight.types.visibility


class BoxPlotOptions(TypedDict, closed=True):
    style_options: NotRequired[
        "capo_quicksight.types.box_plot_style_options.BoxPlotStyleOptions"
    ]
    """<p>The style options of the box plot.</p>"""
    outlier_visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>Determines the visibility of the outlier in a box plot.</p>"""
    all_data_points_visibility: NotRequired[
        "capo_quicksight.types.visibility.Visibility"
    ]
    """<p>Determines the visibility of all data points of the box plot.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BoxPlotOptions) -> dict:
    out: dict = {}
    if "style_options" in value:
        import capo_quicksight.types.box_plot_style_options

        out["StyleOptions"] = (
            capo_quicksight.types.box_plot_style_options._serialize_json(
                value["style_options"]
            )
        )
    if "outlier_visibility" in value:
        import capo_quicksight.types.visibility

        out["OutlierVisibility"] = capo_quicksight.types.visibility._serialize_json(
            value["outlier_visibility"]
        )
    if "all_data_points_visibility" in value:
        import capo_quicksight.types.visibility

        out["AllDataPointsVisibility"] = (
            capo_quicksight.types.visibility._serialize_json(
                value["all_data_points_visibility"]
            )
        )
    return out


def _deserialize_json(data: dict) -> BoxPlotOptions:
    out: BoxPlotOptions = {}  # type: ignore[typeddict-item]
    if data.get("StyleOptions") is not None:
        import capo_quicksight.types.box_plot_style_options

        out["style_options"] = (
            capo_quicksight.types.box_plot_style_options._deserialize_json(
                data["StyleOptions"]
            )
        )
    if data.get("OutlierVisibility") is not None:
        import capo_quicksight.types.visibility

        out["outlier_visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["OutlierVisibility"]
        )
    if data.get("AllDataPointsVisibility") is not None:
        import capo_quicksight.types.visibility

        out["all_data_points_visibility"] = (
            capo_quicksight.types.visibility._deserialize_json(
                data["AllDataPointsVisibility"]
            )
        )
    return out
