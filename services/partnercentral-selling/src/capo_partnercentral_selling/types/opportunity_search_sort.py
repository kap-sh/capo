"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchSort``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_search_sort_name
    import capo_partnercentral_selling.types.sort_order


class OpportunitySearchSort(TypedDict, closed=True):
    sort_by: "capo_partnercentral_selling.types.opportunity_search_sort_name.OpportunitySearchSortName"
    """<p>The field to sort the results by.</p>"""
    sort_order: "capo_partnercentral_selling.types.sort_order.SortOrder"
    """<p>The direction of the sort, either ascending or descending.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchSort) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.opportunity_search_sort_name

    out["SortBy"] = (
        capo_partnercentral_selling.types.opportunity_search_sort_name.serialize_aws_json_1_0(
            value["sort_by"]
        )
    )
    import capo_partnercentral_selling.types.sort_order

    out["SortOrder"] = (
        capo_partnercentral_selling.types.sort_order.serialize_aws_json_1_0(
            value["sort_order"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchSort:
    out: OpportunitySearchSort = {}  # type: ignore[typeddict-item]
    if data.get("SortBy") is not None:
        import capo_partnercentral_selling.types.opportunity_search_sort_name

        out["sort_by"] = (
            capo_partnercentral_selling.types.opportunity_search_sort_name.deserialize_aws_json_1_0(
                data["SortBy"]
            )
        )
    else:
        import typing

        out["sort_by"] = typing.cast(
            "capo_partnercentral_selling.types.opportunity_search_sort_name.OpportunitySearchSortName",
            "",
        )
    if data.get("SortOrder") is not None:
        import capo_partnercentral_selling.types.sort_order

        out["sort_order"] = (
            capo_partnercentral_selling.types.sort_order.deserialize_aws_json_1_0(
                data["SortOrder"]
            )
        )
    else:
        import typing

        out["sort_order"] = typing.cast(
            "capo_partnercentral_selling.types.sort_order.SortOrder", ""
        )
    return out
