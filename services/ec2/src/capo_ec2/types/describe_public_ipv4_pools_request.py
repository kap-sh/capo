"""Generated from Smithy shape ``com.amazonaws.ec2#DescribePublicIpv4PoolsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.filter_list
    import capo_ec2.types.next_token
    import capo_ec2.types.pool_max_results
    import capo_ec2.types.public_ipv4_pool_id_string_list


class DescribePublicIpv4PoolsRequest(TypedDict, closed=True):
    pool_ids: NotRequired[
        "capo_ec2.types.public_ipv4_pool_id_string_list.PublicIpv4PoolIdStringList"
    ]
    """<p>The IDs of the address pools.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""
    max_results: NotRequired["capo_ec2.types.pool_max_results.PoolMaxResults"]
    """<p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>One or more filters.</p> <ul> <li> <p> <code>tag</code>:<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key <code>Owner</code> and the value <code>TeamA</code>, specify <code>tag:Owner</code> for the filter name and <code>TeamA</code> for the filter value.</p> </li> <li> <p> <code>tag-key</code> - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.</p> </li> </ul>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribePublicIpv4PoolsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "pool_ids" in value:
        import capo_ec2.types.public_ipv4_pool_id_string_list

        capo_ec2.types.public_ipv4_pool_id_string_list._serialize_ec2_query(
            value["pool_ids"], pairs, f"{key_prefix}PoolId"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "filters" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list._serialize_ec2_query(
            value["filters"], pairs, f"{key_prefix}Filter"
        )
