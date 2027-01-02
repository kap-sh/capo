"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeNetworkInterfaceAttributeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.attribute_boolean_value
    import capo_ec2.types.attribute_value
    import capo_ec2.types.boolean
    import capo_ec2.types.group_identifier_list
    import capo_ec2.types.network_interface_attachment
    import capo_ec2.types.string


class DescribeNetworkInterfaceAttributeResult(TypedDict, closed=True):
    attachment: NotRequired[
        "capo_ec2.types.network_interface_attachment.NetworkInterfaceAttachment"
    ]
    """<p>The attachment (if any) of the network interface.</p>"""
    description: NotRequired["capo_ec2.types.attribute_value.AttributeValue"]
    """<p>The description of the network interface.</p>"""
    groups: NotRequired["capo_ec2.types.group_identifier_list.GroupIdentifierList"]
    """<p>The security groups associated with the network interface.</p>"""
    network_interface_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the network interface.</p>"""
    source_dest_check: NotRequired[
        "capo_ec2.types.attribute_boolean_value.AttributeBooleanValue"
    ]
    """<p>Indicates whether source/destination checking is enabled.</p>"""
    associate_public_ip_address: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to assign a public IPv4 address to a network interface. This option can be enabled for any network interface but will only apply to the primary network interface (eth0).</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeNetworkInterfaceAttributeResult:
    out: DescribeNetworkInterfaceAttributeResult = {}  # type: ignore[typeddict-item]
    child_attachment = el.find("attachment")
    if child_attachment is not None:
        import capo_ec2.types.network_interface_attachment

        out["attachment"] = (
            capo_ec2.types.network_interface_attachment._deserialize_ec2_query(
                child_attachment
            )
        )
    child_description = el.find("description")
    if child_description is not None:
        import capo_ec2.types.attribute_value

        out["description"] = capo_ec2.types.attribute_value._deserialize_ec2_query(
            child_description
        )
    child_groups = el.find("groupSet")
    if child_groups is not None:
        import capo_ec2.types.group_identifier_list

        out["groups"] = capo_ec2.types.group_identifier_list._deserialize_ec2_query(
            child_groups
        )
    child_network_interface_id = el.find("networkInterfaceId")
    if child_network_interface_id is not None:
        out["network_interface_id"] = str(child_network_interface_id.text or "")
    child_source_dest_check = el.find("sourceDestCheck")
    if child_source_dest_check is not None:
        import capo_ec2.types.attribute_boolean_value

        out["source_dest_check"] = (
            capo_ec2.types.attribute_boolean_value._deserialize_ec2_query(
                child_source_dest_check
            )
        )
    child_associate_public_ip_address = el.find("associatePublicIpAddress")
    if child_associate_public_ip_address is not None:
        out["associate_public_ip_address"] = (
            child_associate_public_ip_address.text or ""
        ).lower() == "true"
    return out
