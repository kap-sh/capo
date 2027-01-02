"""Generated from Smithy shape ``com.amazonaws.quicksight#TreeMapSortConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.field_sort_options_list
    import capo_quicksight.types.items_limit_configuration


class TreeMapSortConfiguration(TypedDict, closed=True):
    tree_map_sort: NotRequired[
        "capo_quicksight.types.field_sort_options_list.FieldSortOptionsList"
    ]
    """<p>The sort configuration of group by fields.</p>"""
    tree_map_group_items_limit_configuration: NotRequired[
        "capo_quicksight.types.items_limit_configuration.ItemsLimitConfiguration"
    ]
    """<p>The limit on the number of groups that are displayed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TreeMapSortConfiguration) -> dict:
    out: dict = {}
    if "tree_map_sort" in value:
        import capo_quicksight.types.field_sort_options_list

        out["TreeMapSort"] = (
            capo_quicksight.types.field_sort_options_list._serialize_json(
                value["tree_map_sort"]
            )
        )
    if "tree_map_group_items_limit_configuration" in value:
        import capo_quicksight.types.items_limit_configuration

        out["TreeMapGroupItemsLimitConfiguration"] = (
            capo_quicksight.types.items_limit_configuration._serialize_json(
                value["tree_map_group_items_limit_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TreeMapSortConfiguration:
    out: TreeMapSortConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("TreeMapSort") is not None:
        import capo_quicksight.types.field_sort_options_list

        out["tree_map_sort"] = (
            capo_quicksight.types.field_sort_options_list._deserialize_json(
                data["TreeMapSort"]
            )
        )
    if data.get("TreeMapGroupItemsLimitConfiguration") is not None:
        import capo_quicksight.types.items_limit_configuration

        out["tree_map_group_items_limit_configuration"] = (
            capo_quicksight.types.items_limit_configuration._deserialize_json(
                data["TreeMapGroupItemsLimitConfiguration"]
            )
        )
    return out
