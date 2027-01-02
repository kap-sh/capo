"""Generated from Smithy shape ``com.amazonaws.configservice#GetAggregateDiscoveredResourceCountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.grouped_resource_count_list
    import capo_config_service.types.long
    import capo_config_service.types.next_token
    import capo_config_service.types.string_with_char_limit256


class GetAggregateDiscoveredResourceCountsResponse(TypedDict, closed=True):
    total_discovered_resources: "capo_config_service.types.long.Long"
    """<p>The total number of resources that are present in an aggregator with the filters that you provide.</p>"""
    group_by_key: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>The key passed into the request object. If <code>GroupByKey</code> is not provided, the result will be empty.</p>"""
    grouped_resource_counts: NotRequired[
        "capo_config_service.types.grouped_resource_count_list.GroupedResourceCountList"
    ]
    """<p>Returns a list of GroupedResourceCount objects.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetAggregateDiscoveredResourceCountsResponse:
    out: GetAggregateDiscoveredResourceCountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TotalDiscoveredResources") is not None:
        out["total_discovered_resources"] = data["TotalDiscoveredResources"]
    else:
        out["total_discovered_resources"] = 0
    if data.get("GroupByKey") is not None:
        out["group_by_key"] = data["GroupByKey"]
    if data.get("GroupedResourceCounts") is not None:
        import capo_config_service.types.grouped_resource_count_list

        out["grouped_resource_counts"] = (
            capo_config_service.types.grouped_resource_count_list._deserialize_aws_json_1_1(
                data["GroupedResourceCounts"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
