"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVirtualEdgeNetworkGatewayRouteTableAssociationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association


class DeleteVirtualEdgeNetworkGatewayRouteTableAssociationResult(
    TypedDict, closed=True
):
    virtual_edge_network_gateway_route_table_association: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_association.VirtualEdgeNetworkGatewayRouteTableAssociation"
    ]
    """<p>Information about the virtual edge network gateway route table association.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DeleteVirtualEdgeNetworkGatewayRouteTableAssociationResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_route_table_association" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_association

        capo_ec2.types.virtual_edge_network_gateway_route_table_association.serialize_ec2_query(
            value["virtual_edge_network_gateway_route_table_association"],
            pairs,
            f"{key_prefix}VirtualEdgeNetworkGatewayRouteTableAssociation",
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))


def deserialize_ec2_query(
    el: Element,
) -> DeleteVirtualEdgeNetworkGatewayRouteTableAssociationResult:
    out: DeleteVirtualEdgeNetworkGatewayRouteTableAssociationResult = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_route_table_association = el.find(
        "virtualEdgeNetworkGatewayRouteTableAssociation"
    )
    if child_virtual_edge_network_gateway_route_table_association is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_association

        out["virtual_edge_network_gateway_route_table_association"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_table_association.deserialize_ec2_query(
                child_virtual_edge_network_gateway_route_table_association
            )
        )
    child_client_token = el.find("clientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    return out
