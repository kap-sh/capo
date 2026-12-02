"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTargetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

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
def serialize_ec2_query(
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


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteTargetRequest:
    out: VirtualEdgeNetworkGatewayRouteTargetRequest = {}  # type: ignore[typeddict-item]
    child_secondary_subnet_id = el.find("SecondarySubnetId")
    if child_secondary_subnet_id is not None:
        out["secondary_subnet_id"] = str(child_secondary_subnet_id.text or "")
    child_secondary_interface_id = el.find("SecondaryInterfaceId")
    if child_secondary_interface_id is not None:
        out["secondary_interface_id"] = str(child_secondary_interface_id.text or "")
    child_ipv4_address = el.find("Ipv4Address")
    if child_ipv4_address is not None:
        out["ipv4_address"] = str(child_ipv4_address.text or "")
    child_ipv6_address = el.find("Ipv6Address")
    if child_ipv6_address is not None:
        out["ipv6_address"] = str(child_ipv6_address.text or "")
    child_weight = el.find("Weight")
    if child_weight is not None:
        out["weight"] = int(child_weight.text or "")
    return out
