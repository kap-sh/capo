"""Generated from Smithy shape ``com.amazonaws.quicksight#BoxPlotSortConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.field_sort_options_list
    import capo_quicksight.types.pagination_configuration


class BoxPlotSortConfiguration(TypedDict, closed=True):
    category_sort: NotRequired[
        "capo_quicksight.types.field_sort_options_list.FieldSortOptionsList"
    ]
    """<p>The sort configuration of a group by fields.</p>"""
    pagination_configuration: NotRequired[
        "capo_quicksight.types.pagination_configuration.PaginationConfiguration"
    ]
    """<p>The pagination configuration of a table visual or box plot.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BoxPlotSortConfiguration) -> dict:
    out: dict = {}
    if "category_sort" in value:
        import capo_quicksight.types.field_sort_options_list

        out["CategorySort"] = (
            capo_quicksight.types.field_sort_options_list._serialize_json(
                value["category_sort"]
            )
        )
    if "pagination_configuration" in value:
        import capo_quicksight.types.pagination_configuration

        out["PaginationConfiguration"] = (
            capo_quicksight.types.pagination_configuration._serialize_json(
                value["pagination_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> BoxPlotSortConfiguration:
    out: BoxPlotSortConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CategorySort") is not None:
        import capo_quicksight.types.field_sort_options_list

        out["category_sort"] = (
            capo_quicksight.types.field_sort_options_list._deserialize_json(
                data["CategorySort"]
            )
        )
    if data.get("PaginationConfiguration") is not None:
        import capo_quicksight.types.pagination_configuration

        out["pagination_configuration"] = (
            capo_quicksight.types.pagination_configuration._deserialize_json(
                data["PaginationConfiguration"]
            )
        )
    return out
