"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewayRouteTableVirtualInterfaceGroupAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_id
    import capo_ec2.types.local_gateway_route_table_virtual_interface_group_association_id
    import capo_ec2.types.local_gateway_virtual_interface_group_id
    import capo_ec2.types.resource_arn
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class LocalGatewayRouteTableVirtualInterfaceGroupAssociation(TypedDict, closed=True):
    local_gateway_route_table_virtual_interface_group_association_id: NotRequired[
        "capo_ec2.types.local_gateway_route_table_virtual_interface_group_association_id.LocalGatewayRouteTableVirtualInterfaceGroupAssociationId"
    ]
    """<p>The ID of the association.</p>"""
    local_gateway_virtual_interface_group_id: NotRequired[
        "capo_ec2.types.local_gateway_virtual_interface_group_id.LocalGatewayVirtualInterfaceGroupId"
    ]
    """<p>The ID of the virtual interface group.</p>"""
    local_gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the local gateway.</p>"""
    local_gateway_route_table_id: NotRequired[
        "capo_ec2.types.local_gateway_id.LocalGatewayId"
    ]
    """<p>The ID of the local gateway route table.</p>"""
    local_gateway_route_table_arn: NotRequired[
        "capo_ec2.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the local gateway route table for the virtual interface group.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the local gateway virtual interface group association.</p>"""
    state: NotRequired["capo_ec2.types.string.String"]
    """<p>The state of the association.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the association.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> LocalGatewayRouteTableVirtualInterfaceGroupAssociation:
    out: LocalGatewayRouteTableVirtualInterfaceGroupAssociation = {}  # type: ignore[typeddict-item]
    child_local_gateway_route_table_virtual_interface_group_association_id = el.find(
        "localGatewayRouteTableVirtualInterfaceGroupAssociationId"
    )
    if (
        child_local_gateway_route_table_virtual_interface_group_association_id
        is not None
    ):
        out["local_gateway_route_table_virtual_interface_group_association_id"] = str(
            child_local_gateway_route_table_virtual_interface_group_association_id.text
            or ""
        )
    child_local_gateway_virtual_interface_group_id = el.find(
        "localGatewayVirtualInterfaceGroupId"
    )
    if child_local_gateway_virtual_interface_group_id is not None:
        out["local_gateway_virtual_interface_group_id"] = str(
            child_local_gateway_virtual_interface_group_id.text or ""
        )
    child_local_gateway_id = el.find("localGatewayId")
    if child_local_gateway_id is not None:
        out["local_gateway_id"] = str(child_local_gateway_id.text or "")
    child_local_gateway_route_table_id = el.find("localGatewayRouteTableId")
    if child_local_gateway_route_table_id is not None:
        out["local_gateway_route_table_id"] = str(
            child_local_gateway_route_table_id.text or ""
        )
    child_local_gateway_route_table_arn = el.find("localGatewayRouteTableArn")
    if child_local_gateway_route_table_arn is not None:
        out["local_gateway_route_table_arn"] = str(
            child_local_gateway_route_table_arn.text or ""
        )
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        out["state"] = str(child_state.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
