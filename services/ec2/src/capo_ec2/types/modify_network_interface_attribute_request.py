"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyNetworkInterfaceAttributeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.attribute_boolean_value
    import capo_ec2.types.attribute_value
    import capo_ec2.types.boolean
    import capo_ec2.types.connection_tracking_specification_request
    import capo_ec2.types.ena_srd_specification
    import capo_ec2.types.network_interface_attachment_changes
    import capo_ec2.types.network_interface_id
    import capo_ec2.types.security_group_id_string_list
    import capo_ec2.types.subnet_id_list


class ModifyNetworkInterfaceAttributeRequest(TypedDict, closed=True):
    ena_srd_specification: NotRequired[
        "capo_ec2.types.ena_srd_specification.EnaSrdSpecification"
    ]
    """<p>Updates the ENA Express configuration for the network interface that’s attached to the instance.</p>"""
    enable_primary_ipv6: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>If you’re modifying a network interface in a dual-stack or IPv6-only subnet, you have the option to assign a primary IPv6 IP address. A primary IPv6 address is an IPv6 GUA address associated with an ENI that you have enabled to use a primary IPv6 address. Use this option if the instance that this ENI will be attached to relies on its IPv6 address not changing. Amazon Web Services will automatically assign an IPv6 address associated with the ENI attached to your instance to be the primary IPv6 address. Once you enable an IPv6 GUA address to be a primary IPv6, you cannot disable it. When you enable an IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is detached. If you have multiple IPv6 addresses associated with an ENI attached to your instance and you enable a primary IPv6 address, the first IPv6 GUA address associated with the ENI becomes the primary IPv6 address.</p>"""
    connection_tracking_specification: NotRequired[
        "capo_ec2.types.connection_tracking_specification_request.ConnectionTrackingSpecificationRequest"
    ]
    """<p>A connection tracking specification.</p>"""
    associate_public_ip_address: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to assign a public IPv4 address to a network interface. This option can be enabled for any network interface but will only apply to the primary network interface (eth0).</p>"""
    associated_subnet_ids: NotRequired["capo_ec2.types.subnet_id_list.SubnetIdList"]
    """<p>A list of subnet IDs to associate with the network interface.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    network_interface_id: NotRequired[
        "capo_ec2.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The ID of the network interface.</p>"""
    description: NotRequired["capo_ec2.types.attribute_value.AttributeValue"]
    """<p>A description for the network interface.</p>"""
    source_dest_check: NotRequired[
        "capo_ec2.types.attribute_boolean_value.AttributeBooleanValue"
    ]
    """<p>Enable or disable source/destination checks, which ensure that the instance is either the source or the destination of any traffic that it receives. If the value is <code>true</code>, source/destination checks are enabled; otherwise, they are disabled. The default value is <code>true</code>. You must disable source/destination checks if the instance runs services such as network address translation, routing, or firewalls.</p>"""
    groups: NotRequired[
        "capo_ec2.types.security_group_id_string_list.SecurityGroupIdStringList"
    ]
    """<p>Changes the security groups for the network interface. The new set of groups you specify replaces the current set. You must specify at least one group, even if it's just the default security group in the VPC. You must specify the ID of the security group, not the name.</p>"""
    attachment: NotRequired[
        "capo_ec2.types.network_interface_attachment_changes.NetworkInterfaceAttachmentChanges"
    ]
    """<p>Information about the interface attachment. If modifying the <code>delete on termination</code> attribute, you must specify the ID of the interface attachment.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyNetworkInterfaceAttributeRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "ena_srd_specification" in value:
        import capo_ec2.types.ena_srd_specification

        capo_ec2.types.ena_srd_specification._serialize_ec2_query(
            value["ena_srd_specification"], pairs, f"{key_prefix}EnaSrdSpecification"
        )
    if "enable_primary_ipv6" in value:
        pairs.append(
            (
                f"{key_prefix}EnablePrimaryIpv6",
                "true" if value["enable_primary_ipv6"] else "false",
            )
        )
    if "connection_tracking_specification" in value:
        import capo_ec2.types.connection_tracking_specification_request

        capo_ec2.types.connection_tracking_specification_request._serialize_ec2_query(
            value["connection_tracking_specification"],
            pairs,
            f"{key_prefix}ConnectionTrackingSpecification",
        )
    if "associate_public_ip_address" in value:
        pairs.append(
            (
                f"{key_prefix}AssociatePublicIpAddress",
                "true" if value["associate_public_ip_address"] else "false",
            )
        )
    if "associated_subnet_ids" in value:
        import capo_ec2.types.subnet_id_list

        capo_ec2.types.subnet_id_list._serialize_ec2_query(
            value["associated_subnet_ids"], pairs, f"{key_prefix}AssociatedSubnetId"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "network_interface_id" in value:
        pairs.append(
            (f"{key_prefix}NetworkInterfaceId", str(value["network_interface_id"]))
        )
    if "description" in value:
        import capo_ec2.types.attribute_value

        capo_ec2.types.attribute_value._serialize_ec2_query(
            value["description"], pairs, f"{key_prefix}Description"
        )
    if "source_dest_check" in value:
        import capo_ec2.types.attribute_boolean_value

        capo_ec2.types.attribute_boolean_value._serialize_ec2_query(
            value["source_dest_check"], pairs, f"{key_prefix}SourceDestCheck"
        )
    if "groups" in value:
        import capo_ec2.types.security_group_id_string_list

        capo_ec2.types.security_group_id_string_list._serialize_ec2_query(
            value["groups"], pairs, f"{key_prefix}SecurityGroupId"
        )
    if "attachment" in value:
        import capo_ec2.types.network_interface_attachment_changes

        capo_ec2.types.network_interface_attachment_changes._serialize_ec2_query(
            value["attachment"], pairs, f"{key_prefix}Attachment"
        )
