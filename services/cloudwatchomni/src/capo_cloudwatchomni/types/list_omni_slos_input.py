"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListOmniSlosInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.next_token
    import capo_cloudwatchomni.types.slo_filter_criteria
    import capo_cloudwatchomni.types.slo_sort_field
    import capo_cloudwatchomni.types.slo_sort_order
    import capo_cloudwatchomni.types.space_id


class ListOmniSlosInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space."""
    filter_criteria: NotRequired[
        "capo_cloudwatchomni.types.slo_filter_criteria.SloFilterCriteria"
    ]
    """Filters that narrow which SLOs are returned. All members are optional; the names, namePrefix and ids filters are mutually exclusive."""
    sort_by: NotRequired["capo_cloudwatchomni.types.slo_sort_field.SloSortField"]
    """The field to sort results by. Defaults to NAME."""
    sort_order: NotRequired["capo_cloudwatchomni.types.slo_sort_order.SloSortOrder"]
    """The order in which to sort results."""
    next_token: NotRequired["capo_cloudwatchomni.types.next_token.NextToken"]
    """A token to retrieve the next page of results."""
    max_results: NotRequired["int"]
    """The maximum number of SLOs to return per page. Defaults to 50."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListOmniSlosInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    if "filter_criteria" in value:
        import capo_cloudwatchomni.types.slo_filter_criteria

        out["filterCriteria"] = (
            capo_cloudwatchomni.types.slo_filter_criteria._serialize_cbor(
                value["filter_criteria"]
            )
        )
    if "sort_by" in value:
        import capo_cloudwatchomni.types.slo_sort_field

        out["sortBy"] = capo_cloudwatchomni.types.slo_sort_field._serialize_cbor(
            value["sort_by"]
        )
    if "sort_order" in value:
        import capo_cloudwatchomni.types.slo_sort_order

        out["sortOrder"] = capo_cloudwatchomni.types.slo_sort_order._serialize_cbor(
            value["sort_order"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
