"""Generated from Smithy shape ``com.amazonaws.quicksight#ComboChartSortConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.field_sort_options_list
    import capo_quicksight.types.items_limit_configuration


class ComboChartSortConfiguration(TypedDict, closed=True):
    category_sort: NotRequired[
        "capo_quicksight.types.field_sort_options_list.FieldSortOptionsList"
    ]
    """<p>The sort configuration of the category field well in a combo chart.</p>"""
    category_items_limit: NotRequired[
        "capo_quicksight.types.items_limit_configuration.ItemsLimitConfiguration"
    ]
    """<p>The item limit configuration for the category field well of a combo chart.</p>"""
    color_sort: NotRequired[
        "capo_quicksight.types.field_sort_options_list.FieldSortOptionsList"
    ]
    """<p>The sort configuration of the color field well in a combo chart.</p>"""
    color_items_limit: NotRequired[
        "capo_quicksight.types.items_limit_configuration.ItemsLimitConfiguration"
    ]
    """<p>The item limit configuration of the color field well in a combo chart.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComboChartSortConfiguration) -> dict:
    out: dict = {}
    if "category_sort" in value:
        import capo_quicksight.types.field_sort_options_list

        out["CategorySort"] = (
            capo_quicksight.types.field_sort_options_list._serialize_json(
                value["category_sort"]
            )
        )
    if "category_items_limit" in value:
        import capo_quicksight.types.items_limit_configuration

        out["CategoryItemsLimit"] = (
            capo_quicksight.types.items_limit_configuration._serialize_json(
                value["category_items_limit"]
            )
        )
    if "color_sort" in value:
        import capo_quicksight.types.field_sort_options_list

        out["ColorSort"] = (
            capo_quicksight.types.field_sort_options_list._serialize_json(
                value["color_sort"]
            )
        )
    if "color_items_limit" in value:
        import capo_quicksight.types.items_limit_configuration

        out["ColorItemsLimit"] = (
            capo_quicksight.types.items_limit_configuration._serialize_json(
                value["color_items_limit"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ComboChartSortConfiguration:
    out: ComboChartSortConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CategorySort") is not None:
        import capo_quicksight.types.field_sort_options_list

        out["category_sort"] = (
            capo_quicksight.types.field_sort_options_list._deserialize_json(
                data["CategorySort"]
            )
        )
    if data.get("CategoryItemsLimit") is not None:
        import capo_quicksight.types.items_limit_configuration

        out["category_items_limit"] = (
            capo_quicksight.types.items_limit_configuration._deserialize_json(
                data["CategoryItemsLimit"]
            )
        )
    if data.get("ColorSort") is not None:
        import capo_quicksight.types.field_sort_options_list

        out["color_sort"] = (
            capo_quicksight.types.field_sort_options_list._deserialize_json(
                data["ColorSort"]
            )
        )
    if data.get("ColorItemsLimit") is not None:
        import capo_quicksight.types.items_limit_configuration

        out["color_items_limit"] = (
            capo_quicksight.types.items_limit_configuration._deserialize_json(
                data["ColorItemsLimit"]
            )
        )
    return out
