"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#SortCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.order_by


class SortCriteria(TypedDict, closed=True):
    attribute_name: NotRequired["str"]
    """<p>The name of the attribute to sort on.</p>"""
    order_by: NotRequired["capo_accessanalyzer.types.order_by.OrderBy"]
    """<p>The sort order, ascending or descending.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SortCriteria) -> dict:
    out: dict = {}
    if "attribute_name" in value:
        out["attributeName"] = value["attribute_name"]
    if "order_by" in value:
        out["orderBy"] = value["order_by"]
    return out
