"""Generated from Smithy shape ``com.amazonaws.inspector2#SortCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.sort_field
    import capo_inspector2.types.sort_order


class SortCriteria(TypedDict, closed=True):
    field: "capo_inspector2.types.sort_field.SortField"
    """<p>The finding detail field by which results are sorted.</p>"""
    sort_order: "capo_inspector2.types.sort_order.SortOrder"
    """<p>The order by which findings are sorted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SortCriteria) -> dict:
    out: dict = {}
    out["field"] = value["field"]
    out["sortOrder"] = value["sort_order"]
    return out
