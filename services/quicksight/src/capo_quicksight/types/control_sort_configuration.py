"""Generated from Smithy shape ``com.amazonaws.quicksight#ControlSortConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aggregation_sort_configuration
    import capo_quicksight.types.selectable_values_sort


class ControlSortConfiguration(TypedDict, closed=True):
    selectable_values_sort: NotRequired[
        "capo_quicksight.types.selectable_values_sort.SelectableValuesSort"
    ]
    """<p>The sort configuration for user-specified values in the control. Use this option to sort values that are manually entered by users in a dropdown or list control.</p>"""
    control_column_sort: NotRequired[
        "capo_quicksight.types.aggregation_sort_configuration.AggregationSortConfiguration"
    ]
    """<p>The sort configuration for controls that are tied to a dataset column. Use this option to sort control values by an aggregate of a column.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ControlSortConfiguration) -> dict:
    out: dict = {}
    if "selectable_values_sort" in value:
        import capo_quicksight.types.selectable_values_sort

        out["SelectableValuesSort"] = (
            capo_quicksight.types.selectable_values_sort._serialize_json(
                value["selectable_values_sort"]
            )
        )
    if "control_column_sort" in value:
        import capo_quicksight.types.aggregation_sort_configuration

        out["ControlColumnSort"] = (
            capo_quicksight.types.aggregation_sort_configuration._serialize_json(
                value["control_column_sort"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ControlSortConfiguration:
    out: ControlSortConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("SelectableValuesSort") is not None:
        import capo_quicksight.types.selectable_values_sort

        out["selectable_values_sort"] = (
            capo_quicksight.types.selectable_values_sort._deserialize_json(
                data["SelectableValuesSort"]
            )
        )
    if data.get("ControlColumnSort") is not None:
        import capo_quicksight.types.aggregation_sort_configuration

        out["control_column_sort"] = (
            capo_quicksight.types.aggregation_sort_configuration._deserialize_json(
                data["ControlColumnSort"]
            )
        )
    return out
