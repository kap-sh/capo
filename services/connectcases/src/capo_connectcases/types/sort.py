"""Generated from Smithy shape ``com.amazonaws.connectcases#Sort``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.field_id
    import capo_connectcases.types.order


class Sort(TypedDict, closed=True):
    field_id: "capo_connectcases.types.field_id.FieldId"
    """<p>Unique identifier of a field.</p>"""
    sort_order: "capo_connectcases.types.order.Order"
    """<p>Whether results should be sorted in ascending or descending order.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Sort) -> dict:
    out: dict = {}
    out["fieldId"] = value["field_id"]
    out["sortOrder"] = value["sort_order"]
    return out
