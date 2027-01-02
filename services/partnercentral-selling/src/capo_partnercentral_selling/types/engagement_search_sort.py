"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSearchSort``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_search_sort_name
    import capo_partnercentral_selling.types.sort_order


class EngagementSearchSort(TypedDict, closed=True):
    sort_by: "capo_partnercentral_selling.types.engagement_search_sort_name.EngagementSearchSortName"
    """<p>The field to sort the results by.</p>"""
    sort_order: "capo_partnercentral_selling.types.sort_order.SortOrder"
    """<p>The direction of the sort, either ascending or descending.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EngagementSearchSort) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.engagement_search_sort_name

    out["SortBy"] = (
        capo_partnercentral_selling.types.engagement_search_sort_name._serialize_aws_json_1_0(
            value["sort_by"]
        )
    )
    import capo_partnercentral_selling.types.sort_order

    out["SortOrder"] = (
        capo_partnercentral_selling.types.sort_order._serialize_aws_json_1_0(
            value["sort_order"]
        )
    )
    return out
