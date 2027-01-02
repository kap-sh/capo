"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySort``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_sort_name
    import capo_partnercentral_selling.types.sort_order


class OpportunitySort(TypedDict, closed=True):
    sort_order: "capo_partnercentral_selling.types.sort_order.SortOrder"
    """<p>Sort order.</p> <p>Default: <code>Descending</code> </p>"""
    sort_by: (
        "capo_partnercentral_selling.types.opportunity_sort_name.OpportunitySortName"
    )
    """<p>Field name to sort by.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OpportunitySort) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.sort_order

    out["SortOrder"] = (
        capo_partnercentral_selling.types.sort_order._serialize_aws_json_1_0(
            value["sort_order"]
        )
    )
    import capo_partnercentral_selling.types.opportunity_sort_name

    out["SortBy"] = (
        capo_partnercentral_selling.types.opportunity_sort_name._serialize_aws_json_1_0(
            value["sort_by"]
        )
    )
    return out
