"""Generated from Smithy shape ``com.amazonaws.quicksight#PluginVisualTableQuerySort``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.plugin_visual_items_limit_configuration
    import capo_quicksight.types.row_sort_list


class PluginVisualTableQuerySort(TypedDict, closed=True):
    row_sort: NotRequired["capo_quicksight.types.row_sort_list.RowSortList"]
    """<p>Determines how data is sorted in the response.</p>"""
    items_limit_configuration: NotRequired[
        "capo_quicksight.types.plugin_visual_items_limit_configuration.PluginVisualItemsLimitConfiguration"
    ]
    """<p>The maximum amount of data to be returned by a query.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PluginVisualTableQuerySort) -> dict:
    out: dict = {}
    if "row_sort" in value:
        import capo_quicksight.types.row_sort_list

        out["RowSort"] = capo_quicksight.types.row_sort_list._serialize_json(
            value["row_sort"]
        )
    if "items_limit_configuration" in value:
        import capo_quicksight.types.plugin_visual_items_limit_configuration

        out["ItemsLimitConfiguration"] = (
            capo_quicksight.types.plugin_visual_items_limit_configuration._serialize_json(
                value["items_limit_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PluginVisualTableQuerySort:
    out: PluginVisualTableQuerySort = {}  # type: ignore[typeddict-item]
    if data.get("RowSort") is not None:
        import capo_quicksight.types.row_sort_list

        out["row_sort"] = capo_quicksight.types.row_sort_list._deserialize_json(
            data["RowSort"]
        )
    if data.get("ItemsLimitConfiguration") is not None:
        import capo_quicksight.types.plugin_visual_items_limit_configuration

        out["items_limit_configuration"] = (
            capo_quicksight.types.plugin_visual_items_limit_configuration._deserialize_json(
                data["ItemsLimitConfiguration"]
            )
        )
    return out
