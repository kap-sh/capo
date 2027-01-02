"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMulticastGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.membership_type
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_attachment_resource_type


class TransitGatewayMulticastGroup(TypedDict, closed=True):
    group_ip_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IP address assigned to the transit gateway multicast group.</p>"""
    transit_gateway_attachment_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the transit gateway attachment.</p>"""
    subnet_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the subnet.</p>"""
    resource_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the resource.</p>"""
    resource_type: NotRequired[
        "capo_ec2.types.transit_gateway_attachment_resource_type.TransitGatewayAttachmentResourceType"
    ]
    """<p>The type of resource, for example a VPC attachment.</p>"""
    resource_owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p> The ID of the Amazon Web Services account that owns the transit gateway multicast domain group resource.</p>"""
    network_interface_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the transit gateway attachment.</p>"""
    group_member: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates that the resource is a transit gateway multicast group member.</p>"""
    group_source: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates that the resource is a transit gateway multicast group member.</p>"""
    member_type: NotRequired["capo_ec2.types.membership_type.MembershipType"]
    """<p>The member type (for example, <code>static</code>).</p>"""
    source_type: NotRequired["capo_ec2.types.membership_type.MembershipType"]
    """<p>The source type.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayMulticastGroup:
    out: TransitGatewayMulticastGroup = {}  # type: ignore[typeddict-item]
    child_group_ip_address = el.find("groupIpAddress")
    if child_group_ip_address is not None:
        out["group_ip_address"] = str(child_group_ip_address.text or "")
    child_transit_gateway_attachment_id = el.find("transitGatewayAttachmentId")
    if child_transit_gateway_attachment_id is not None:
        out["transit_gateway_attachment_id"] = str(
            child_transit_gateway_attachment_id.text or ""
        )
    child_subnet_id = el.find("subnetId")
    if child_subnet_id is not None:
        out["subnet_id"] = str(child_subnet_id.text or "")
    child_resource_id = el.find("resourceId")
    if child_resource_id is not None:
        out["resource_id"] = str(child_resource_id.text or "")
    child_resource_type = el.find("resourceType")
    if child_resource_type is not None:
        import capo_ec2.types.transit_gateway_attachment_resource_type

        out["resource_type"] = (
            capo_ec2.types.transit_gateway_attachment_resource_type._deserialize_ec2_query(
                child_resource_type
            )
        )
    child_resource_owner_id = el.find("resourceOwnerId")
    if child_resource_owner_id is not None:
        out["resource_owner_id"] = str(child_resource_owner_id.text or "")
    child_network_interface_id = el.find("networkInterfaceId")
    if child_network_interface_id is not None:
        out["network_interface_id"] = str(child_network_interface_id.text or "")
    child_group_member = el.find("groupMember")
    if child_group_member is not None:
        out["group_member"] = (child_group_member.text or "").lower() == "true"
    child_group_source = el.find("groupSource")
    if child_group_source is not None:
        out["group_source"] = (child_group_source.text or "").lower() == "true"
    child_member_type = el.find("memberType")
    if child_member_type is not None:
        import capo_ec2.types.membership_type

        out["member_type"] = capo_ec2.types.membership_type._deserialize_ec2_query(
            child_member_type
        )
    child_source_type = el.find("sourceType")
    if child_source_type is not None:
        import capo_ec2.types.membership_type

        out["source_type"] = capo_ec2.types.membership_type._deserialize_ec2_query(
            child_source_type
        )
    return out
