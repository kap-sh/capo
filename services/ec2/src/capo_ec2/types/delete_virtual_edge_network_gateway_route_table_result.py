"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVirtualEdgeNetworkGatewayRouteTableResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_route_table


class DeleteVirtualEdgeNetworkGatewayRouteTableResult(TypedDict, closed=True):
    virtual_edge_network_gateway_route_table: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table.VirtualEdgeNetworkGatewayRouteTable"
    ]
    """<p>Information about the virtual edge network gateway route table.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DeleteVirtualEdgeNetworkGatewayRouteTableResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_route_table" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_table

        capo_ec2.types.virtual_edge_network_gateway_route_table.serialize_ec2_query(
            value["virtual_edge_network_gateway_route_table"],
            pairs,
            f"{key_prefix}VirtualEdgeNetworkGatewayRouteTable",
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))


def deserialize_ec2_query(
    el: Element,
) -> DeleteVirtualEdgeNetworkGatewayRouteTableResult:
    out: DeleteVirtualEdgeNetworkGatewayRouteTableResult = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_route_table = el.find(
        "virtualEdgeNetworkGatewayRouteTable"
    )
    if child_virtual_edge_network_gateway_route_table is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_table

        out["virtual_edge_network_gateway_route_table"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_table.deserialize_ec2_query(
                child_virtual_edge_network_gateway_route_table
            )
        )
    child_client_token = el.find("clientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    return out
