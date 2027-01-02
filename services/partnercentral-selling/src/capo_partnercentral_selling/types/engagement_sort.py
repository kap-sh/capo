"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSort``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_sort_name
    import capo_partnercentral_selling.types.sort_order


class EngagementSort(TypedDict, closed=True):
    sort_order: "capo_partnercentral_selling.types.sort_order.SortOrder"
    """<p>The order in which to sort the results.</p>"""
    sort_by: "capo_partnercentral_selling.types.engagement_sort_name.EngagementSortName"
    """<p>The field by which to sort the results.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EngagementSort) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.sort_order

    out["SortOrder"] = (
        capo_partnercentral_selling.types.sort_order._serialize_aws_json_1_0(
            value["sort_order"]
        )
    )
    import capo_partnercentral_selling.types.engagement_sort_name

    out["SortBy"] = (
        capo_partnercentral_selling.types.engagement_sort_name._serialize_aws_json_1_0(
            value["sort_by"]
        )
    )
    return out
