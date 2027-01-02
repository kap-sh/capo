"""Generated from Smithy shape ``com.amazonaws.quicksight#ChartAxisLabelOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.axis_label_options_list
    import capo_quicksight.types.visibility


class ChartAxisLabelOptions(TypedDict, closed=True):
    visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>The visibility of an axis label on a chart. Choose one of the following options:</p> <ul> <li> <p> <code>VISIBLE</code>: Shows the axis.</p> </li> <li> <p> <code>HIDDEN</code>: Hides the axis.</p> </li> </ul>"""
    sort_icon_visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>The visibility configuration of the sort icon on a chart's axis label.</p>"""
    axis_label_options: NotRequired[
        "capo_quicksight.types.axis_label_options_list.AxisLabelOptionsList"
    ]
    """<p>The label options for a chart axis.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ChartAxisLabelOptions) -> dict:
    out: dict = {}
    if "visibility" in value:
        import capo_quicksight.types.visibility

        out["Visibility"] = capo_quicksight.types.visibility._serialize_json(
            value["visibility"]
        )
    if "sort_icon_visibility" in value:
        import capo_quicksight.types.visibility

        out["SortIconVisibility"] = capo_quicksight.types.visibility._serialize_json(
            value["sort_icon_visibility"]
        )
    if "axis_label_options" in value:
        import capo_quicksight.types.axis_label_options_list

        out["AxisLabelOptions"] = (
            capo_quicksight.types.axis_label_options_list._serialize_json(
                value["axis_label_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ChartAxisLabelOptions:
    out: ChartAxisLabelOptions = {}  # type: ignore[typeddict-item]
    if data.get("Visibility") is not None:
        import capo_quicksight.types.visibility

        out["visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["Visibility"]
        )
    if data.get("SortIconVisibility") is not None:
        import capo_quicksight.types.visibility

        out["sort_icon_visibility"] = (
            capo_quicksight.types.visibility._deserialize_json(
                data["SortIconVisibility"]
            )
        )
    if data.get("AxisLabelOptions") is not None:
        import capo_quicksight.types.axis_label_options_list

        out["axis_label_options"] = (
            capo_quicksight.types.axis_label_options_list._deserialize_json(
                data["AxisLabelOptions"]
            )
        )
    return out
