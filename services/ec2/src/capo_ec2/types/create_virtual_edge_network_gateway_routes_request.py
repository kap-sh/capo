"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVirtualEdgeNetworkGatewayRoutesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.virtual_edge_network_gateway_route_request_list
    import capo_ec2.types.virtual_edge_network_gateway_route_table_id


class CreateVirtualEdgeNetworkGatewayRoutesRequest(TypedDict, closed=True):
    virtual_edge_network_gateway_route_table_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_id.VirtualEdgeNetworkGatewayRouteTableId"
    ]
    """<p>The ID of the virtual edge network gateway route table.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    routes: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_request_list.VirtualEdgeNetworkGatewayRouteRequestList"
    ]
    """<p>The routes to create.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: CreateVirtualEdgeNetworkGatewayRoutesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_route_table_id" in value:
        pairs.append(
            (
                f"{key_prefix}VirtualEdgeNetworkGatewayRouteTableId",
                str(value["virtual_edge_network_gateway_route_table_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "routes" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_request_list

        capo_ec2.types.virtual_edge_network_gateway_route_request_list.serialize_ec2_query(
            value["routes"], pairs, f"{key_prefix}Route"
        )


def deserialize_ec2_query(el: Element) -> CreateVirtualEdgeNetworkGatewayRoutesRequest:
    out: CreateVirtualEdgeNetworkGatewayRoutesRequest = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_route_table_id = el.find(
        "VirtualEdgeNetworkGatewayRouteTableId"
    )
    if child_virtual_edge_network_gateway_route_table_id is not None:
        out["virtual_edge_network_gateway_route_table_id"] = str(
            child_virtual_edge_network_gateway_route_table_id.text or ""
        )
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    child_routes = el.find("Route")
    if child_routes is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_request_list

        out["routes"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_request_list.deserialize_ec2_query(
                child_routes
            )
        )
    return out
