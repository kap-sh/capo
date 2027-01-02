"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTable``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.virtual_edge_network_gateway_id
    import capo_ec2.types.virtual_edge_network_gateway_route_table_address_type
    import capo_ec2.types.virtual_edge_network_gateway_route_table_id
    import capo_ec2.types.virtual_edge_network_gateway_route_table_state


class VirtualEdgeNetworkGatewayRouteTable(TypedDict, closed=True):
    virtual_edge_network_gateway_route_table_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_id.VirtualEdgeNetworkGatewayRouteTableId"
    ]
    """<p>The ID of the route table.</p>"""
    virtual_edge_network_gateway_route_table_arn: NotRequired[
        "capo_ec2.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the route table.</p>"""
    virtual_edge_network_gateway_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_id.VirtualEdgeNetworkGatewayId"
    ]
    """<p>The ID of the virtual edge network gateway that contains the route table.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the route table.</p>"""
    address_type: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_address_type.VirtualEdgeNetworkGatewayRouteTableAddressType"
    ]
    """<p>The address family of the route table.</p>"""
    availability_zone_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Availability Zone of the route table.</p>"""
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone of the route table.</p>"""
    state: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_state.VirtualEdgeNetworkGatewayRouteTableState"
    ]
    """<p>The state of the route table.</p>"""
    state_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason for the current state of the route table.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the route table.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteTable:
    out: VirtualEdgeNetworkGatewayRouteTable = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_route_table_id = el.find(
        "virtualEdgeNetworkGatewayRouteTableId"
    )
    if child_virtual_edge_network_gateway_route_table_id is not None:
        out["virtual_edge_network_gateway_route_table_id"] = str(
            child_virtual_edge_network_gateway_route_table_id.text or ""
        )
    child_virtual_edge_network_gateway_route_table_arn = el.find(
        "virtualEdgeNetworkGatewayRouteTableArn"
    )
    if child_virtual_edge_network_gateway_route_table_arn is not None:
        out["virtual_edge_network_gateway_route_table_arn"] = str(
            child_virtual_edge_network_gateway_route_table_arn.text or ""
        )
    child_virtual_edge_network_gateway_id = el.find("virtualEdgeNetworkGatewayId")
    if child_virtual_edge_network_gateway_id is not None:
        out["virtual_edge_network_gateway_id"] = str(
            child_virtual_edge_network_gateway_id.text or ""
        )
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_address_type = el.find("addressType")
    if child_address_type is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_address_type

        out["address_type"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_table_address_type._deserialize_ec2_query(
                child_address_type
            )
        )
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_state

        out["state"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_table_state._deserialize_ec2_query(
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
