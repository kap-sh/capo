"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSetStringFilterCondition``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.column_name
    import capo_quicksight.types.data_set_string_comparison_filter_condition
    import capo_quicksight.types.data_set_string_list_filter_condition


class DataSetStringFilterCondition(TypedDict, closed=True):
    column_name: NotRequired["capo_quicksight.types.column_name.ColumnName"]
    """<p>The name of the string column to filter.</p>"""
    comparison_filter_condition: NotRequired[
        "capo_quicksight.types.data_set_string_comparison_filter_condition.DataSetStringComparisonFilterCondition"
    ]
    """<p>A comparison-based filter condition for the string column.</p>"""
    list_filter_condition: NotRequired[
        "capo_quicksight.types.data_set_string_list_filter_condition.DataSetStringListFilterCondition"
    ]
    """<p>A list-based filter condition that includes or excludes values from a specified list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetStringFilterCondition) -> dict:
    out: dict = {}
    if "column_name" in value:
        out["ColumnName"] = value["column_name"]
    if "comparison_filter_condition" in value:
        import capo_quicksight.types.data_set_string_comparison_filter_condition

        out["ComparisonFilterCondition"] = (
            capo_quicksight.types.data_set_string_comparison_filter_condition._serialize_json(
                value["comparison_filter_condition"]
            )
        )
    if "list_filter_condition" in value:
        import capo_quicksight.types.data_set_string_list_filter_condition

        out["ListFilterCondition"] = (
            capo_quicksight.types.data_set_string_list_filter_condition._serialize_json(
                value["list_filter_condition"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DataSetStringFilterCondition:
    out: DataSetStringFilterCondition = {}  # type: ignore[typeddict-item]
    if data.get("ColumnName") is not None:
        out["column_name"] = data["ColumnName"]
    if data.get("ComparisonFilterCondition") is not None:
        import capo_quicksight.types.data_set_string_comparison_filter_condition

        out["comparison_filter_condition"] = (
            capo_quicksight.types.data_set_string_comparison_filter_condition._deserialize_json(
                data["ComparisonFilterCondition"]
            )
        )
    if data.get("ListFilterCondition") is not None:
        import capo_quicksight.types.data_set_string_list_filter_condition

        out["list_filter_condition"] = (
            capo_quicksight.types.data_set_string_list_filter_condition._deserialize_json(
                data["ListFilterCondition"]
            )
        )
    return out


def _redact_sensitive(value: DataSetStringFilterCondition) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "comparison_filter_condition" in value:
        import capo_quicksight.types.data_set_string_comparison_filter_condition

        out["comparison_filter_condition"] = (
            capo_quicksight.types.data_set_string_comparison_filter_condition._redact_sensitive(
                value["comparison_filter_condition"]
            )
        )
    if "list_filter_condition" in value:
        import capo_quicksight.types.data_set_string_list_filter_condition

        out["list_filter_condition"] = (
            capo_quicksight.types.data_set_string_list_filter_condition._redact_sensitive(
                value["list_filter_condition"]
            )
        )
    return out
