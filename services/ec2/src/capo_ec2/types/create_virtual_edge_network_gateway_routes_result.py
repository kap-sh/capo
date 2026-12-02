"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVirtualEdgeNetworkGatewayRoutesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_route_list


class CreateVirtualEdgeNetworkGatewayRoutesResult(TypedDict, closed=True):
    virtual_edge_network_gateway_routes: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_list.VirtualEdgeNetworkGatewayRouteList"
    ]
    """<p>Information about the routes that were created.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: CreateVirtualEdgeNetworkGatewayRoutesResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_routes" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_list

        capo_ec2.types.virtual_edge_network_gateway_route_list.serialize_ec2_query(
            value["virtual_edge_network_gateway_routes"],
            pairs,
            f"{key_prefix}VirtualEdgeNetworkGatewayRouteSet",
        )


def deserialize_ec2_query(el: Element) -> CreateVirtualEdgeNetworkGatewayRoutesResult:
    out: CreateVirtualEdgeNetworkGatewayRoutesResult = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_routes = el.find(
        "virtualEdgeNetworkGatewayRouteSet"
    )
    if child_virtual_edge_network_gateway_routes is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_list

        out["virtual_edge_network_gateway_routes"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_list.deserialize_ec2_query(
                child_virtual_edge_network_gateway_routes
            )
        )
    return out
