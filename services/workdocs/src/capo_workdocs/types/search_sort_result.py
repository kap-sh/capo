"""Generated from Smithy shape ``com.amazonaws.workdocs#SearchSortResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.order_by_field_type
    import capo_workdocs.types.sort_order


class SearchSortResult(TypedDict, closed=True):
    field: NotRequired["capo_workdocs.types.order_by_field_type.OrderByFieldType"]
    """<p>Sort search results based on this field name.</p>"""
    order: NotRequired["capo_workdocs.types.sort_order.SortOrder"]
    """<p>Sort direction.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchSortResult) -> dict:
    out: dict = {}
    if "field" in value:
        import capo_workdocs.types.order_by_field_type

        out["Field"] = capo_workdocs.types.order_by_field_type._serialize_json(
            value["field"]
        )
    if "order" in value:
        import capo_workdocs.types.sort_order

        out["Order"] = capo_workdocs.types.sort_order._serialize_json(value["order"])
    return out
