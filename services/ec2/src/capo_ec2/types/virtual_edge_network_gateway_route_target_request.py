"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTargetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.secondary_interface_id
    import capo_ec2.types.secondary_subnet_id
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_route_weight


class VirtualEdgeNetworkGatewayRouteTargetRequest(TypedDict, closed=True):
    secondary_subnet_id: NotRequired[
        "capo_ec2.types.secondary_subnet_id.SecondarySubnetId"
    ]
    """<p>The ID of the secondary subnet.</p>"""
    secondary_interface_id: NotRequired[
        "capo_ec2.types.secondary_interface_id.SecondaryInterfaceId"
    ]
    """<p>The ID of the secondary interface.</p>"""
    ipv4_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 address of the target.</p>"""
    ipv6_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 address of the target.</p>"""
    weight: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_weight.VirtualEdgeNetworkGatewayRouteWeight"
    ]
    """<p>The weight of the target. A weight of 1 sends traffic to the target. A weight of 0 stops sending traffic to the target. The default is 1.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteTargetRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "secondary_subnet_id" in value:
        pairs.append(
            (f"{key_prefix}SecondarySubnetId", str(value["secondary_subnet_id"]))
        )
    if "secondary_interface_id" in value:
        pairs.append(
            (f"{key_prefix}SecondaryInterfaceId", str(value["secondary_interface_id"]))
        )
    if "ipv4_address" in value:
        pairs.append((f"{key_prefix}Ipv4Address", str(value["ipv4_address"])))
    if "ipv6_address" in value:
        pairs.append((f"{key_prefix}Ipv6Address", str(value["ipv6_address"])))
    if "weight" in value:
        pairs.append((f"{key_prefix}Weight", str(value["weight"])))
