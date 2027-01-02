"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGateway``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.virtual_edge_network_gateway_id
    import capo_ec2.types.virtual_edge_network_gateway_state


class VirtualEdgeNetworkGateway(TypedDict, closed=True):
    virtual_edge_network_gateway_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_id.VirtualEdgeNetworkGatewayId"
    ]
    """<p>The ID of the virtual edge network gateway.</p>"""
    virtual_edge_network_gateway_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the virtual edge network gateway.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the virtual edge network gateway.</p>"""
    secondary_network_id: NotRequired[
        "capo_ec2.types.secondary_network_id.SecondaryNetworkId"
    ]
    """<p>The ID of the secondary network that contains the virtual edge network gateway.</p>"""
    availability_zone_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Availability Zone of the virtual edge network gateway.</p>"""
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone of the virtual edge network gateway.</p>"""
    state: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_state.VirtualEdgeNetworkGatewayState"
    ]
    """<p>The state of the virtual edge network gateway.</p>"""
    state_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason for the current state of the virtual edge network gateway.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the virtual edge network gateway.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGateway:
    out: VirtualEdgeNetworkGateway = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_id = el.find("virtualEdgeNetworkGatewayId")
    if child_virtual_edge_network_gateway_id is not None:
        out["virtual_edge_network_gateway_id"] = str(
            child_virtual_edge_network_gateway_id.text or ""
        )
    child_virtual_edge_network_gateway_arn = el.find("virtualEdgeNetworkGatewayArn")
    if child_virtual_edge_network_gateway_arn is not None:
        out["virtual_edge_network_gateway_arn"] = str(
            child_virtual_edge_network_gateway_arn.text or ""
        )
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_secondary_network_id = el.find("secondaryNetworkId")
    if child_secondary_network_id is not None:
        out["secondary_network_id"] = str(child_secondary_network_id.text or "")
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.virtual_edge_network_gateway_state

        out["state"] = (
            capo_ec2.types.virtual_edge_network_gateway_state._deserialize_ec2_query(
                child_state
            )
        )
    child_state_reason = el.find("stateReason")
    if child_state_reason is not None:
        out["state_reason"] = str(child_state_reason.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
