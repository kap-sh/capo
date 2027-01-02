"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeRouteServerEndpointsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.filter_list
    import capo_ec2.types.route_server_endpoint_ids_list
    import capo_ec2.types.route_server_max_results
    import capo_ec2.types.string


class DescribeRouteServerEndpointsRequest(TypedDict, closed=True):
    route_server_endpoint_ids: NotRequired[
        "capo_ec2.types.route_server_endpoint_ids_list.RouteServerEndpointIdsList"
    ]
    """<p>The IDs of the route server endpoints to describe.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token for the next page of results.</p>"""
    max_results: NotRequired[
        "capo_ec2.types.route_server_max_results.RouteServerMaxResults"
    ]
    """<p>The maximum number of results to return with a single call.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>One or more filters to apply to the describe request.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeRouteServerEndpointsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "route_server_endpoint_ids" in value:
        import capo_ec2.types.route_server_endpoint_ids_list

        capo_ec2.types.route_server_endpoint_ids_list._serialize_ec2_query(
            value["route_server_endpoint_ids"],
            pairs,
            f"{key_prefix}RouteServerEndpointId",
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
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
