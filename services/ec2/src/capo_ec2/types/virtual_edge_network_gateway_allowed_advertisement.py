"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayAllowedAdvertisement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_pool_id
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_state
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type_list
    import capo_ec2.types.virtual_edge_network_gateway_id


class VirtualEdgeNetworkGatewayAllowedAdvertisement(TypedDict, closed=True):
    virtual_edge_network_gateway_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_id.VirtualEdgeNetworkGatewayId"
    ]
    """<p>The ID of the virtual edge network gateway.</p>"""
    ipam_pool_id: NotRequired["capo_ec2.types.ipam_pool_id.IpamPoolId"]
    """<p>The ID of the IPAM pool that manages the CIDR block.</p>"""
    ipv4_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block that the virtual edge network gateway is allowed to advertise.</p>"""
    ipv6_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block that the virtual edge network gateway is allowed to advertise.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the allowed advertisement.</p>"""
    state: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_state.VirtualEdgeNetworkGatewayAllowedAdvertisementState"
    ]
    """<p>The state of the allowed advertisement.</p>"""
    state_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason for the current state of the allowed advertisement.</p>"""
    types: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type_list.VirtualEdgeNetworkGatewayAllowedAdvertisementTypeList"
    ]
    """<p>The locations where the CIDR block can be advertised.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayAllowedAdvertisement:
    out: VirtualEdgeNetworkGatewayAllowedAdvertisement = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_id = el.find("virtualEdgeNetworkGatewayId")
    if child_virtual_edge_network_gateway_id is not None:
        out["virtual_edge_network_gateway_id"] = str(
            child_virtual_edge_network_gateway_id.text or ""
        )
    child_ipam_pool_id = el.find("ipamPoolId")
    if child_ipam_pool_id is not None:
        out["ipam_pool_id"] = str(child_ipam_pool_id.text or "")
    child_ipv4_cidr_block = el.find("ipv4CidrBlock")
    if child_ipv4_cidr_block is not None:
        out["ipv4_cidr_block"] = str(child_ipv4_cidr_block.text or "")
    child_ipv6_cidr_block = el.find("ipv6CidrBlock")
    if child_ipv6_cidr_block is not None:
        out["ipv6_cidr_block"] = str(child_ipv6_cidr_block.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_state

        out["state"] = (
            capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_state._deserialize_ec2_query(
                child_state
            )
        )
    child_state_reason = el.find("stateReason")
    if child_state_reason is not None:
        out["state_reason"] = str(child_state_reason.text or "")
    child_types = el.find("typeSet")
    if child_types is not None:
        import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type_list

        out["types"] = (
            capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type_list._deserialize_ec2_query(
                child_types
            )
        )
    return out
