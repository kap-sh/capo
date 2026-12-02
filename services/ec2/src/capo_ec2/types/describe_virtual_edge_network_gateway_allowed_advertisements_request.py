"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.describe_virtual_edge_network_gateway_allowed_advertisements_max_results
    import capo_ec2.types.filter_list
    import capo_ec2.types.string


class DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsRequest(
    TypedDict, closed=True
):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>The filters. The following are the possible values:</p> <ul> <li> <p> <code>ipam-pool-id</code> – The ID of the IPAM pool.</p> </li> <li> <p> <code>ipv4-cidr-block</code> – The IPv4 CIDR block of the allowed advertisement.</p> </li> <li> <p> <code>ipv6-cidr-block</code> – The IPv6 CIDR block of the allowed advertisement.</p> </li> <li> <p> <code>owner-id</code> – The ID of the Amazon Web Services account that owns the allowed advertisement.</p> </li> <li> <p> <code>state</code> – The state of the allowed advertisement (<code>create-in-progress</code> | <code>create-complete</code> | <code>create-failed</code> | <code>delete-in-progress</code> | <code>delete-complete</code> | <code>delete-failed</code>).</p> </li> <li> <p> <code>types</code> – A location where the CIDR block can be advertised (<code>internet</code> | <code>aws-global-network</code>).</p> </li> <li> <p> <code>virtual-edge-network-gateway-id</code> – The ID of the virtual edge network gateway.</p> </li> </ul>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_virtual_edge_network_gateway_allowed_advertisements_max_results.DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsMaxResults"
    ]
    """<p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token for the next page of results.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "filters" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list.serialize_ec2_query(
            value["filters"], pairs, f"{key_prefix}Filter"
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))


def deserialize_ec2_query(
    el: Element,
) -> DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsRequest:
    out: DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsRequest = {}  # type: ignore[typeddict-item]
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    child_filters = el.find("Filter")
    if child_filters is not None:
        import capo_ec2.types.filter_list

        out["filters"] = capo_ec2.types.filter_list.deserialize_ec2_query(child_filters)
    child_max_results = el.find("MaxResults")
    if child_max_results is not None:
        out["max_results"] = int(child_max_results.text or "")
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
