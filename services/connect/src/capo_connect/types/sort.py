"""Generated from Smithy shape ``com.amazonaws.connect#Sort``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.sort_order
    import capo_connect.types.sortable_field_name


class Sort(TypedDict, closed=True):
    field_name: "capo_connect.types.sortable_field_name.SortableFieldName"
    """<p>The name of the field on which to sort.</p>"""
    order: "capo_connect.types.sort_order.SortOrder"
    """<p>An ascending or descending sort.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Sort) -> dict:
    out: dict = {}
    import capo_connect.types.sortable_field_name

    out["FieldName"] = capo_connect.types.sortable_field_name._serialize_json(
        value["field_name"]
    )
    import capo_connect.types.sort_order

    out["Order"] = capo_connect.types.sort_order._serialize_json(value["order"])
    return out
