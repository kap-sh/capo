"""Generated from Smithy shape ``com.amazonaws.wafv2#ListEventsByWebACLRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.api_pattern_filter_list
    import capo_wafv2.types.event_filter_list
    import capo_wafv2.types.event_include_field_list
    import capo_wafv2.types.event_next_marker
    import capo_wafv2.types.event_pagination_limit
    import capo_wafv2.types.event_sort_by
    import capo_wafv2.types.resource_arn
    import capo_wafv2.types.scope
    import capo_wafv2.types.sort_order
    import capo_wafv2.types.time_window


class ListEventsByWebACLRequest(TypedDict, closed=True):
    scope: "capo_wafv2.types.scope.Scope"
    """<p>Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use <code>CLOUDFRONT</code>.</p> <p>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows: </p> <ul> <li> <p>CLI - Specify the Region when you use the CloudFront scope: <code>--scope=CLOUDFRONT --region=us-east-1</code>. </p> </li> <li> <p>API and SDKs - For all calls, use the Region endpoint us-east-1. </p> </li> </ul>"""
    web_acl_arn: "capo_wafv2.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the web ACL whose events you want to retrieve.</p>"""
    time_window: NotRequired["capo_wafv2.types.time_window.TimeWindow"]
    """<p>The time range for the events to return. If you don't specify a time window, WAF returns events from the past year. The time window can't be longer than one year.</p>"""
    filters: NotRequired["capo_wafv2.types.event_filter_list.EventFilterList"]
    """<p>Filters that narrow the results by event category or by the Amazon Resource Name (ARN) of the protected resource. You can specify up to 8 filters.</p>"""
    api_pattern_filters: NotRequired[
        "capo_wafv2.types.api_pattern_filter_list.ApiPatternFilterList"
    ]
    """<p>Filters that narrow the results to events that involve the specified API patterns. If you specify more than one API pattern filter, WAF returns the events that match any of the filters. You can specify up to 20 API pattern filters.</p>"""
    limit: NotRequired["capo_wafv2.types.event_pagination_limit.EventPaginationLimit"]
    """<p>The maximum number of events that you want WAF to return for this request. Valid values are 1 to 20. If more events are available, WAF returns a <code>NextMarker</code> value in the response that you can use in a subsequent call to get the next batch of events.</p>"""
    next_marker: NotRequired["capo_wafv2.types.event_next_marker.EventNextMarker"]
    """<p>When you request a list of objects with a <code>Limit</code> setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a <code>NextMarker</code> value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.</p> <p>The marker is valid only for a request with the same <code>WebAclArn</code>, <code>TimeWindow</code>, <code>Filters</code>, <code>SortBy</code>, and <code>SortOrder</code> settings as the request that returned it.</p>"""
    sort_order: NotRequired["capo_wafv2.types.sort_order.SortOrder"]
    """<p>The order in which WAF sorts the events. Valid values:</p> <ul> <li> <p> <code>ASC</code> - Sort in ascending order.</p> </li> <li> <p> <code>DESC</code> - Sort in descending order. This is the default.</p> </li> </ul>"""
    sort_by: NotRequired["capo_wafv2.types.event_sort_by.EventSortBy"]
    """<p>The field that WAF sorts the events by. Valid values:</p> <ul> <li> <p> <code>CONFIDENCE</code> - Sort by the confidence level of the event detection.</p> </li> <li> <p> <code>END_TIME</code> - Sort by the time that the event ended.</p> </li> <li> <p> <code>START_TIME</code> - Sort by the time that the event started.</p> </li> </ul>"""
    include: NotRequired[
        "capo_wafv2.types.event_include_field_list.EventIncludeFieldList"
    ]
    """<p>Additional fields to return with each event summary. By default, the response includes only the default summary fields.</p> <p>Specify <code>TIMELINE</code> to return the timeline of each event in <code>ApiSecurityEventDetail$Timeline</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListEventsByWebACLRequest) -> dict:
    out: dict = {}
    import capo_wafv2.types.scope

    out["Scope"] = capo_wafv2.types.scope.serialize_aws_json_1_1(value["scope"])
    out["WebAclArn"] = value["web_acl_arn"]
    if "time_window" in value:
        import capo_wafv2.types.time_window

        out["TimeWindow"] = capo_wafv2.types.time_window.serialize_aws_json_1_1(
            value["time_window"]
        )
    if "filters" in value:
        import capo_wafv2.types.event_filter_list

        out["Filters"] = capo_wafv2.types.event_filter_list.serialize_aws_json_1_1(
            value["filters"]
        )
    if "api_pattern_filters" in value:
        import capo_wafv2.types.api_pattern_filter_list

        out["ApiPatternFilters"] = (
            capo_wafv2.types.api_pattern_filter_list.serialize_aws_json_1_1(
                value["api_pattern_filters"]
            )
        )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_marker" in value:
        out["NextMarker"] = value["next_marker"]
    if "sort_order" in value:
        import capo_wafv2.types.sort_order

        out["SortOrder"] = capo_wafv2.types.sort_order.serialize_aws_json_1_1(
            value["sort_order"]
        )
    if "sort_by" in value:
        import capo_wafv2.types.event_sort_by

        out["SortBy"] = capo_wafv2.types.event_sort_by.serialize_aws_json_1_1(
            value["sort_by"]
        )
    if "include" in value:
        import capo_wafv2.types.event_include_field_list

        out["Include"] = (
            capo_wafv2.types.event_include_field_list.serialize_aws_json_1_1(
                value["include"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListEventsByWebACLRequest:
    out: ListEventsByWebACLRequest = {}  # type: ignore[typeddict-item]
    if data.get("Scope") is not None:
        import capo_wafv2.types.scope

        out["scope"] = capo_wafv2.types.scope.deserialize_aws_json_1_1(data["Scope"])
    else:
        import typing

        out["scope"] = typing.cast("capo_wafv2.types.scope.Scope", "")
    if data.get("WebAclArn") is not None:
        out["web_acl_arn"] = data["WebAclArn"]
    else:
        out["web_acl_arn"] = ""
    if data.get("TimeWindow") is not None:
        import capo_wafv2.types.time_window

        out["time_window"] = capo_wafv2.types.time_window.deserialize_aws_json_1_1(
            data["TimeWindow"]
        )
    if data.get("Filters") is not None:
        import capo_wafv2.types.event_filter_list

        out["filters"] = capo_wafv2.types.event_filter_list.deserialize_aws_json_1_1(
            data["Filters"]
        )
    if data.get("ApiPatternFilters") is not None:
        import capo_wafv2.types.api_pattern_filter_list

        out["api_pattern_filters"] = (
            capo_wafv2.types.api_pattern_filter_list.deserialize_aws_json_1_1(
                data["ApiPatternFilters"]
            )
        )
    if data.get("Limit") is not None:
        out["limit"] = data["Limit"]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("SortOrder") is not None:
        import capo_wafv2.types.sort_order

        out["sort_order"] = capo_wafv2.types.sort_order.deserialize_aws_json_1_1(
            data["SortOrder"]
        )
    if data.get("SortBy") is not None:
        import capo_wafv2.types.event_sort_by

        out["sort_by"] = capo_wafv2.types.event_sort_by.deserialize_aws_json_1_1(
            data["SortBy"]
        )
    if data.get("Include") is not None:
        import capo_wafv2.types.event_include_field_list

        out["include"] = (
            capo_wafv2.types.event_include_field_list.deserialize_aws_json_1_1(
                data["Include"]
            )
        )
    return out
