"""Generated from Smithy shape ``com.amazonaws.connect#SearchNotificationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.max_result100
    import capo_connect.types.next_token
    import capo_connect.types.notification_search_criteria
    import capo_connect.types.notification_search_filter


class SearchNotificationsRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Amazon Connect instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>The token for the next set of results. Use the value returned in the previous response to retrieve the next page of results.</p>"""
    max_results: NotRequired["capo_connect.types.max_result100.MaxResult100"]
    """<p>The maximum number of results to return per page. Valid range is 1-100.</p>"""
    search_filter: NotRequired[
        "capo_connect.types.notification_search_filter.NotificationSearchFilter"
    ]
    """<p>Filters to apply to the search results, such as tag-based filters.</p>"""
    search_criteria: NotRequired[
        "capo_connect.types.notification_search_criteria.NotificationSearchCriteria"
    ]
    """<p>The search criteria to apply when searching for notifications. Supports filtering by notification ID and message content using comparison types such as STARTS_WITH, CONTAINS, and EXACT.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchNotificationsRequest) -> dict:
    out: dict = {}
    out["InstanceId"] = value["instance_id"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "search_filter" in value:
        import capo_connect.types.notification_search_filter

        out["SearchFilter"] = (
            capo_connect.types.notification_search_filter._serialize_json(
                value["search_filter"]
            )
        )
    if "search_criteria" in value:
        import capo_connect.types.notification_search_criteria

        out["SearchCriteria"] = (
            capo_connect.types.notification_search_criteria._serialize_json(
                value["search_criteria"]
            )
        )
    return out
