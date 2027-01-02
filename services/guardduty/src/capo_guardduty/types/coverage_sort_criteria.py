"""Generated from Smithy shape ``com.amazonaws.guardduty#CoverageSortCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.coverage_sort_key
    import capo_guardduty.types.order_by


class CoverageSortCriteria(TypedDict, closed=True):
    attribute_name: NotRequired[
        "capo_guardduty.types.coverage_sort_key.CoverageSortKey"
    ]
    """<p>Represents the field name used to sort the coverage details.</p> <note> <p>Replace the enum value <code>CLUSTER_NAME</code> with <code>EKS_CLUSTER_NAME</code>. <code>CLUSTER_NAME</code> has been deprecated.</p> </note>"""
    order_by: NotRequired["capo_guardduty.types.order_by.OrderBy"]
    """<p>The order in which the sorted findings are to be displayed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CoverageSortCriteria) -> dict:
    out: dict = {}
    if "attribute_name" in value:
        import capo_guardduty.types.coverage_sort_key

        out["attributeName"] = capo_guardduty.types.coverage_sort_key._serialize_json(
            value["attribute_name"]
        )
    if "order_by" in value:
        import capo_guardduty.types.order_by

        out["orderBy"] = capo_guardduty.types.order_by._serialize_json(
            value["order_by"]
        )
    return out
