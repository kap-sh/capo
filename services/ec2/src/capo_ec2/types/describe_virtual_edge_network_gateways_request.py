"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVirtualEdgeNetworkGatewaysRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.describe_virtual_edge_network_gateways_max_results
    import capo_ec2.types.filter_list
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_id_list


class DescribeVirtualEdgeNetworkGatewaysRequest(TypedDict, closed=True):
    virtual_edge_network_gateway_ids: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_id_list.VirtualEdgeNetworkGatewayIdList"
    ]
    """<p>The IDs of the virtual edge network gateways.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>The filters. The following are the possible values:</p> <ul> <li> <p> <code>owner-id</code> – The ID of the Amazon Web Services account that owns the virtual edge network gateway.</p> </li> <li> <p> <code>secondary-network-id</code> – The ID of the secondary network.</p> </li> <li> <p> <code>state</code> – The state of the virtual edge network gateway (<code>create-in-progress</code> | <code>create-complete</code> | <code>create-failed</code> | <code>update-in-progress</code> | <code>update-complete</code> | <code>update-failed</code> | <code>delete-in-progress</code> | <code>delete-complete</code> | <code>delete-failed</code>).</p> </li> <li> <p> <code>tag</code>:<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key <code>Owner</code> and the value <code>TeamA</code>, specify <code>tag:Owner</code> for the filter name and <code>TeamA</code> for the filter value.</p> </li> <li> <p> <code>tag-key</code> – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.</p> </li> <li> <p> <code>virtual-edge-network-gateway-arn</code> – The ARN of the virtual edge network gateway.</p> </li> <li> <p> <code>virtual-edge-network-gateway-id</code> – The ID of the virtual edge network gateway.</p> </li> </ul>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_virtual_edge_network_gateways_max_results.DescribeVirtualEdgeNetworkGatewaysMaxResults"
    ]
    """<p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token for the next page of results.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DescribeVirtualEdgeNetworkGatewaysRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_ids" in value:
        import capo_ec2.types.virtual_edge_network_gateway_id_list

        capo_ec2.types.virtual_edge_network_gateway_id_list.serialize_ec2_query(
            value["virtual_edge_network_gateway_ids"],
            pairs,
            f"{key_prefix}VirtualEdgeNetworkGatewayId",
        )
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


def deserialize_ec2_query(el: Element) -> DescribeVirtualEdgeNetworkGatewaysRequest:
    out: DescribeVirtualEdgeNetworkGatewaysRequest = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_ids = el.find("VirtualEdgeNetworkGatewayId")
    if child_virtual_edge_network_gateway_ids is not None:
        import capo_ec2.types.virtual_edge_network_gateway_id_list

        out["virtual_edge_network_gateway_ids"] = (
            capo_ec2.types.virtual_edge_network_gateway_id_list.deserialize_ec2_query(
                child_virtual_edge_network_gateway_ids
            )
        )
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
