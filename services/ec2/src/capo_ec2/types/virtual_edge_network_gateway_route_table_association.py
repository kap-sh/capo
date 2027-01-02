"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTableAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_subnet_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association_bgp_options
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association_id
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association_state
    import capo_ec2.types.virtual_edge_network_gateway_route_table_id


class VirtualEdgeNetworkGatewayRouteTableAssociation(TypedDict, closed=True):
    virtual_edge_network_gateway_route_table_association_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_association_id.VirtualEdgeNetworkGatewayRouteTableAssociationId"
    ]
    """<p>The ID of the association.</p>"""
    virtual_edge_network_gateway_route_table_association_arn: NotRequired[
        "capo_ec2.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the association.</p>"""
    virtual_edge_network_gateway_route_table_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_id.VirtualEdgeNetworkGatewayRouteTableId"
    ]
    """<p>The ID of the virtual edge network gateway route table.</p>"""
    secondary_subnet_id: NotRequired[
        "capo_ec2.types.secondary_subnet_id.SecondarySubnetId"
    ]
    """<p>The ID of the secondary subnet.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the association.</p>"""
    availability_zone_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Availability Zone of the association.</p>"""
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone of the association.</p>"""
    bgp_options: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_association_bgp_options.VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions"
    ]
    """<p>The BGP options for routes advertised by route server peers in the secondary subnet.</p>"""
    state: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_association_state.VirtualEdgeNetworkGatewayRouteTableAssociationState"
    ]
    """<p>The state of the association.</p>"""
    state_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason for the current state of the association.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the association.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayRouteTableAssociation:
    out: VirtualEdgeNetworkGatewayRouteTableAssociation = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_route_table_association_id = el.find(
        "virtualEdgeNetworkGatewayRouteTableAssociationId"
    )
    if child_virtual_edge_network_gateway_route_table_association_id is not None:
        out["virtual_edge_network_gateway_route_table_association_id"] = str(
            child_virtual_edge_network_gateway_route_table_association_id.text or ""
        )
    child_virtual_edge_network_gateway_route_table_association_arn = el.find(
        "virtualEdgeNetworkGatewayRouteTableAssociationArn"
    )
    if child_virtual_edge_network_gateway_route_table_association_arn is not None:
        out["virtual_edge_network_gateway_route_table_association_arn"] = str(
            child_virtual_edge_network_gateway_route_table_association_arn.text or ""
        )
    child_virtual_edge_network_gateway_route_table_id = el.find(
        "virtualEdgeNetworkGatewayRouteTableId"
    )
    if child_virtual_edge_network_gateway_route_table_id is not None:
        out["virtual_edge_network_gateway_route_table_id"] = str(
            child_virtual_edge_network_gateway_route_table_id.text or ""
        )
    child_secondary_subnet_id = el.find("secondarySubnetId")
    if child_secondary_subnet_id is not None:
        out["secondary_subnet_id"] = str(child_secondary_subnet_id.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_bgp_options = el.find("bgpOptions")
    if child_bgp_options is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_association_bgp_options

        out["bgp_options"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_table_association_bgp_options._deserialize_ec2_query(
                child_bgp_options
            )
        )
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_association_state

        out["state"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_table_association_state._deserialize_ec2_query(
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
