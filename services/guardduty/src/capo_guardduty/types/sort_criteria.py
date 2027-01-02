"""Generated from Smithy shape ``com.amazonaws.guardduty#SortCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.order_by
    import capo_guardduty.types.string


class SortCriteria(TypedDict, closed=True):
    attribute_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>Represents the finding attribute, such as <code>accountId</code>, that sorts the findings.</p>"""
    order_by: NotRequired["capo_guardduty.types.order_by.OrderBy"]
    """<p>The order by which the sorted findings are to be displayed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SortCriteria) -> dict:
    out: dict = {}
    if "attribute_name" in value:
        out["attributeName"] = value["attribute_name"]
    if "order_by" in value:
        import capo_guardduty.types.order_by

        out["orderBy"] = capo_guardduty.types.order_by._serialize_json(
            value["order_by"]
        )
    return out
