"""Generated from Smithy shape ``com.amazonaws.wafv2#ListEventActorsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.event_actor_sort_by
    import capo_wafv2.types.event_next_marker
    import capo_wafv2.types.pagination_limit
    import capo_wafv2.types.scope
    import capo_wafv2.types.time_window


class ListEventActorsRequest(TypedDict, closed=True):
    scope: "capo_wafv2.types.scope.Scope"
    """<p>Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use <code>CLOUDFRONT</code>.</p> <p>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows: </p> <ul> <li> <p>CLI - Specify the Region when you use the CloudFront scope: <code>--scope=CLOUDFRONT --region=us-east-1</code>. </p> </li> <li> <p>API and SDKs - For all calls, use the Region endpoint us-east-1. </p> </li> </ul>"""
    time_window: "capo_wafv2.types.time_window.TimeWindow"
    """<p>The time range for the event actors to return. The time window can't be longer than one year.</p>"""
    sort_by: NotRequired["capo_wafv2.types.event_actor_sort_by.EventActorSortBy"]
    """<p>The field to sort event actors by. The only supported value is <code>EVENT_COUNT</code>.</p>"""
    limit: NotRequired["capo_wafv2.types.pagination_limit.PaginationLimit"]
    """<p>The maximum number of event actors that you want WAF to return for this request. Valid values are 1 to 100. If more event actors are available, WAF returns a <code>NextMarker</code> value in the response that you can use in a subsequent call to get the next batch of event actors.</p>"""
    next_marker: NotRequired["capo_wafv2.types.event_next_marker.EventNextMarker"]
    """<p>When you request a list of objects with a <code>Limit</code> setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a <code>NextMarker</code> value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListEventActorsRequest) -> dict:
    out: dict = {}
    import capo_wafv2.types.scope

    out["Scope"] = capo_wafv2.types.scope._serialize_aws_json_1_1(value["scope"])
    import capo_wafv2.types.time_window

    out["TimeWindow"] = capo_wafv2.types.time_window._serialize_aws_json_1_1(
        value["time_window"]
    )
    if "sort_by" in value:
        import capo_wafv2.types.event_actor_sort_by

        out["SortBy"] = capo_wafv2.types.event_actor_sort_by._serialize_aws_json_1_1(
            value["sort_by"]
        )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_marker" in value:
        out["NextMarker"] = value["next_marker"]
    return out
