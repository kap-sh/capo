"""Generated from Smithy shape ``com.amazonaws.quicksight#WordCloudSortConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.field_sort_options_list
    import capo_quicksight.types.items_limit_configuration


class WordCloudSortConfiguration(TypedDict, closed=True):
    category_items_limit: NotRequired[
        "capo_quicksight.types.items_limit_configuration.ItemsLimitConfiguration"
    ]
    """<p>The limit on the number of groups that are displayed in a word cloud.</p>"""
    category_sort: NotRequired[
        "capo_quicksight.types.field_sort_options_list.FieldSortOptionsList"
    ]
    """<p>The sort configuration of group by fields.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WordCloudSortConfiguration) -> dict:
    out: dict = {}
    if "category_items_limit" in value:
        import capo_quicksight.types.items_limit_configuration

        out["CategoryItemsLimit"] = (
            capo_quicksight.types.items_limit_configuration._serialize_json(
                value["category_items_limit"]
            )
        )
    if "category_sort" in value:
        import capo_quicksight.types.field_sort_options_list

        out["CategorySort"] = (
            capo_quicksight.types.field_sort_options_list._serialize_json(
                value["category_sort"]
            )
        )
    return out


def _deserialize_json(data: dict) -> WordCloudSortConfiguration:
    out: WordCloudSortConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CategoryItemsLimit") is not None:
        import capo_quicksight.types.items_limit_configuration

        out["category_items_limit"] = (
            capo_quicksight.types.items_limit_configuration._deserialize_json(
                data["CategoryItemsLimit"]
            )
        )
    if data.get("CategorySort") is not None:
        import capo_quicksight.types.field_sort_options_list

        out["category_sort"] = (
            capo_quicksight.types.field_sort_options_list._deserialize_json(
                data["CategorySort"]
            )
        )
    return out
