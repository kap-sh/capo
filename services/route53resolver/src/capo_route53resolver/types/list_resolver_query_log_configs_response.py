"""Generated from Smithy shape ``com.amazonaws.route53resolver#ListResolverQueryLogConfigsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.count
    import capo_route53resolver.types.next_token
    import capo_route53resolver.types.resolver_query_log_config_list


class ListResolverQueryLogConfigsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_route53resolver.types.next_token.NextToken"]
    """<p>If there are more than <code>MaxResults</code> query logging configurations, you can submit another <code>ListResolverQueryLogConfigs</code> request to get the next group of configurations. In the next request, specify the value of <code>NextToken</code> from the previous response. </p>"""
    total_count: "capo_route53resolver.types.count.Count"
    """<p>The total number of query logging configurations that were created by the current account in the specified Region. This count can differ from the number of query logging configurations that are returned in a <code>ListResolverQueryLogConfigs</code> response, depending on the values that you specify in the request.</p>"""
    total_filtered_count: "capo_route53resolver.types.count.Count"
    """<p>The total number of query logging configurations that were created by the current account in the specified Region and that match the filters that were specified in the <code>ListResolverQueryLogConfigs</code> request. For the total number of query logging configurations that were created by the current account in the specified Region, see <code>TotalCount</code>.</p>"""
    resolver_query_log_configs: NotRequired[
        "capo_route53resolver.types.resolver_query_log_config_list.ResolverQueryLogConfigList"
    ]
    """<p>A list that contains one <code>ResolverQueryLogConfig</code> element for each query logging configuration that matches the values that you specified for <code>Filter</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListResolverQueryLogConfigsResponse:
    out: ListResolverQueryLogConfigsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("TotalCount") is not None:
        out["total_count"] = data["TotalCount"]
    else:
        out["total_count"] = 0
    if data.get("TotalFilteredCount") is not None:
        out["total_filtered_count"] = data["TotalFilteredCount"]
    else:
        out["total_filtered_count"] = 0
    if data.get("ResolverQueryLogConfigs") is not None:
        import capo_route53resolver.types.resolver_query_log_config_list

        out["resolver_query_log_configs"] = (
            capo_route53resolver.types.resolver_query_log_config_list._deserialize_aws_json_1_1(
                data["ResolverQueryLogConfigs"]
            )
        )
    return out
