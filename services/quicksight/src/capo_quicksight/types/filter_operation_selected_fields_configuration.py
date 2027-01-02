"""Generated from Smithy shape ``com.amazonaws.quicksight#FilterOperationSelectedFieldsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.custom_action_column_list
    import capo_quicksight.types.selected_field_list
    import capo_quicksight.types.selected_field_options


class FilterOperationSelectedFieldsConfiguration(TypedDict, closed=True):
    selected_fields: NotRequired[
        "capo_quicksight.types.selected_field_list.SelectedFieldList"
    ]
    """<p>Chooses the fields that are filtered in <code>CustomActionFilterOperation</code>.</p>"""
    selected_field_options: NotRequired[
        "capo_quicksight.types.selected_field_options.SelectedFieldOptions"
    ]
    """<p>A structure that contains the options that choose which fields are filtered in the <code>CustomActionFilterOperation</code>.</p> <p>Valid values are defined as follows:</p> <ul> <li> <p> <code>ALL_FIELDS</code>: Applies the filter operation to all fields.</p> </li> </ul>"""
    selected_columns: NotRequired[
        "capo_quicksight.types.custom_action_column_list.CustomActionColumnList"
    ]
    """<p>The selected columns of a dataset.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FilterOperationSelectedFieldsConfiguration) -> dict:
    out: dict = {}
    if "selected_fields" in value:
        import capo_quicksight.types.selected_field_list

        out["SelectedFields"] = (
            capo_quicksight.types.selected_field_list._serialize_json(
                value["selected_fields"]
            )
        )
    if "selected_field_options" in value:
        import capo_quicksight.types.selected_field_options

        out["SelectedFieldOptions"] = (
            capo_quicksight.types.selected_field_options._serialize_json(
                value["selected_field_options"]
            )
        )
    if "selected_columns" in value:
        import capo_quicksight.types.custom_action_column_list

        out["SelectedColumns"] = (
            capo_quicksight.types.custom_action_column_list._serialize_json(
                value["selected_columns"]
            )
        )
    return out


def _deserialize_json(data: dict) -> FilterOperationSelectedFieldsConfiguration:
    out: FilterOperationSelectedFieldsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("SelectedFields") is not None:
        import capo_quicksight.types.selected_field_list

        out["selected_fields"] = (
            capo_quicksight.types.selected_field_list._deserialize_json(
                data["SelectedFields"]
            )
        )
    if data.get("SelectedFieldOptions") is not None:
        import capo_quicksight.types.selected_field_options

        out["selected_field_options"] = (
            capo_quicksight.types.selected_field_options._deserialize_json(
                data["SelectedFieldOptions"]
            )
        )
    if data.get("SelectedColumns") is not None:
        import capo_quicksight.types.custom_action_column_list

        out["selected_columns"] = (
            capo_quicksight.types.custom_action_column_list._deserialize_json(
                data["SelectedColumns"]
            )
        )
    return out
