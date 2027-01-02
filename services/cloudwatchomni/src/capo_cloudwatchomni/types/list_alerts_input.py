"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListAlertsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.alert_filter_criteria
    import capo_cloudwatchomni.types.alert_sort_field
    import capo_cloudwatchomni.types.alert_sort_order
    import capo_cloudwatchomni.types.next_token
    import capo_cloudwatchomni.types.space_id


class ListAlertsInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space."""
    filter_criteria: NotRequired[
        "capo_cloudwatchomni.types.alert_filter_criteria.AlertFilterCriteria"
    ]
    """Filter criteria narrowing which alerts are returned. All members are optional; the three name/id filters are mutually exclusive."""
    sort_by: NotRequired["capo_cloudwatchomni.types.alert_sort_field.AlertSortField"]
    """The field to sort results by."""
    sort_order: NotRequired["capo_cloudwatchomni.types.alert_sort_order.AlertSortOrder"]
    """The order in which to sort results."""
    next_token: NotRequired["capo_cloudwatchomni.types.next_token.NextToken"]
    """A token to retrieve the next page of results."""
    max_results: NotRequired["int"]
    """The maximum number of alerts to return per page."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListAlertsInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    if "filter_criteria" in value:
        import capo_cloudwatchomni.types.alert_filter_criteria

        out["filterCriteria"] = (
            capo_cloudwatchomni.types.alert_filter_criteria._serialize_cbor(
                value["filter_criteria"]
            )
        )
    if "sort_by" in value:
        import capo_cloudwatchomni.types.alert_sort_field

        out["sortBy"] = capo_cloudwatchomni.types.alert_sort_field._serialize_cbor(
            value["sort_by"]
        )
    if "sort_order" in value:
        import capo_cloudwatchomni.types.alert_sort_order

        out["sortOrder"] = capo_cloudwatchomni.types.alert_sort_order._serialize_cbor(
            value["sort_order"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
