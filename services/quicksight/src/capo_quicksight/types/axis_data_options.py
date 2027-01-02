"""Generated from Smithy shape ``com.amazonaws.quicksight#AxisDataOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.date_axis_options
    import capo_quicksight.types.numeric_axis_options


class AxisDataOptions(TypedDict, closed=True):
    numeric_axis_options: NotRequired[
        "capo_quicksight.types.numeric_axis_options.NumericAxisOptions"
    ]
    """<p>The options for an axis with a numeric field.</p>"""
    date_axis_options: NotRequired[
        "capo_quicksight.types.date_axis_options.DateAxisOptions"
    ]
    """<p>The options for an axis with a date field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AxisDataOptions) -> dict:
    out: dict = {}
    if "numeric_axis_options" in value:
        import capo_quicksight.types.numeric_axis_options

        out["NumericAxisOptions"] = (
            capo_quicksight.types.numeric_axis_options._serialize_json(
                value["numeric_axis_options"]
            )
        )
    if "date_axis_options" in value:
        import capo_quicksight.types.date_axis_options

        out["DateAxisOptions"] = (
            capo_quicksight.types.date_axis_options._serialize_json(
                value["date_axis_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AxisDataOptions:
    out: AxisDataOptions = {}  # type: ignore[typeddict-item]
    if data.get("NumericAxisOptions") is not None:
        import capo_quicksight.types.numeric_axis_options

        out["numeric_axis_options"] = (
            capo_quicksight.types.numeric_axis_options._deserialize_json(
                data["NumericAxisOptions"]
            )
        )
    if data.get("DateAxisOptions") is not None:
        import capo_quicksight.types.date_axis_options

        out["date_axis_options"] = (
            capo_quicksight.types.date_axis_options._deserialize_json(
                data["DateAxisOptions"]
            )
        )
    return out
