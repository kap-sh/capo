"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterface``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.associated_subnet_list
    import capo_ec2.types.boolean
    import capo_ec2.types.connection_tracking_configuration
    import capo_ec2.types.group_identifier_list
    import capo_ec2.types.ipv4_prefixes_list
    import capo_ec2.types.ipv6_prefixes_list
    import capo_ec2.types.network_interface_association
    import capo_ec2.types.network_interface_attachment
    import capo_ec2.types.network_interface_ipv6_addresses_list
    import capo_ec2.types.network_interface_private_ip_address_list
    import capo_ec2.types.network_interface_status
    import capo_ec2.types.network_interface_type
    import capo_ec2.types.operator_response
    import capo_ec2.types.public_ip_dns_name_options
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class NetworkInterface(TypedDict, closed=True):
    association: NotRequired[
        "capo_ec2.types.network_interface_association.NetworkInterfaceAssociation"
    ]
    """<p>The association information for an Elastic IP address (IPv4) associated with the network interface.</p>"""
    attachment: NotRequired[
        "capo_ec2.types.network_interface_attachment.NetworkInterfaceAttachment"
    ]
    """<p>The network interface attachment.</p>"""
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone.</p>"""
    connection_tracking_configuration: NotRequired[
        "capo_ec2.types.connection_tracking_configuration.ConnectionTrackingConfiguration"
    ]
    """<p>A security group connection tracking configuration that enables you to set the timeout for connection tracking on an Elastic network interface. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts">Connection tracking timeouts</a> in the <i>Amazon EC2 User Guide</i>.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description.</p>"""
    groups: NotRequired["capo_ec2.types.group_identifier_list.GroupIdentifierList"]
    """<p>Any security groups for the network interface.</p>"""
    interface_type: NotRequired[
        "capo_ec2.types.network_interface_type.NetworkInterfaceType"
    ]
    """<p>The type of network interface.</p>"""
    ipv6_addresses: NotRequired[
        "capo_ec2.types.network_interface_ipv6_addresses_list.NetworkInterfaceIpv6AddressesList"
    ]
    """<p>The IPv6 addresses associated with the network interface.</p>"""
    mac_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The MAC address.</p>"""
    network_interface_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the network interface.</p>"""
    outpost_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the Outpost.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account ID of the owner of the network interface.</p>"""
    private_dns_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The private hostname. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html">EC2 instance hostnames, DNS names, and domains</a> in the <i>Amazon EC2 User Guide</i>.</p>"""
    public_dns_name: NotRequired["capo_ec2.types.string.String"]
    """<p>A public hostname. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html">EC2 instance hostnames, DNS names, and domains</a> in the <i>Amazon EC2 User Guide</i>.</p>"""
    public_ip_dns_name_options: NotRequired[
        "capo_ec2.types.public_ip_dns_name_options.PublicIpDnsNameOptions"
    ]
    """<p>Public hostname type options. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html">EC2 instance hostnames, DNS names, and domains</a> in the <i>Amazon EC2 User Guide</i>.</p>"""
    private_ip_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 address of the network interface within the subnet.</p>"""
    private_ip_addresses: NotRequired[
        "capo_ec2.types.network_interface_private_ip_address_list.NetworkInterfacePrivateIpAddressList"
    ]
    """<p>The private IPv4 addresses associated with the network interface.</p>"""
    ipv4_prefixes: NotRequired["capo_ec2.types.ipv4_prefixes_list.Ipv4PrefixesList"]
    """<p>The IPv4 prefixes that are assigned to the network interface.</p>"""
    ipv6_prefixes: NotRequired["capo_ec2.types.ipv6_prefixes_list.Ipv6PrefixesList"]
    """<p>The IPv6 prefixes that are assigned to the network interface.</p>"""
    requester_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The alias or Amazon Web Services account ID of the principal or service that created the network interface.</p>"""
    requester_managed: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the network interface is being managed by Amazon Web Services.</p>"""
    source_dest_check: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether source/destination checking is enabled.</p>"""
    status: NotRequired[
        "capo_ec2.types.network_interface_status.NetworkInterfaceStatus"
    ]
    """<p>The status of the network interface.</p>"""
    subnet_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the subnet.</p>"""
    tag_set: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the network interface.</p>"""
    vpc_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the VPC.</p>"""
    deny_all_igw_traffic: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether a network interface with an IPv6 address is unreachable from the public internet. If the value is <code>true</code>, inbound traffic from the internet is dropped and you cannot assign an elastic IP address to the network interface. The network interface is reachable from peered VPCs and resources connected through a transit gateway, including on-premises networks.</p>"""
    ipv6_native: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether this is an IPv6 only network interface.</p>"""
    ipv6_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 globally unique address associated with the network interface.</p>"""
    operator: NotRequired["capo_ec2.types.operator_response.OperatorResponse"]
    """<p>The service provider that manages the network interface.</p>"""
    associated_subnets: NotRequired[
        "capo_ec2.types.associated_subnet_list.AssociatedSubnetList"
    ]
    """<p>The subnets associated with this network interface.</p>"""
    availability_zone_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Availability Zone.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkInterface:
    out: NetworkInterface = {}  # type: ignore[typeddict-item]
    child_association = el.find("association")
    if child_association is not None:
        import capo_ec2.types.network_interface_association

        out["association"] = (
            capo_ec2.types.network_interface_association._deserialize_ec2_query(
                child_association
            )
        )
    child_attachment = el.find("attachment")
    if child_attachment is not None:
        import capo_ec2.types.network_interface_attachment

        out["attachment"] = (
            capo_ec2.types.network_interface_attachment._deserialize_ec2_query(
                child_attachment
            )
        )
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_connection_tracking_configuration = el.find("connectionTrackingConfiguration")
    if child_connection_tracking_configuration is not None:
        import capo_ec2.types.connection_tracking_configuration

        out["connection_tracking_configuration"] = (
            capo_ec2.types.connection_tracking_configuration._deserialize_ec2_query(
                child_connection_tracking_configuration
            )
        )
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_groups = el.find("groupSet")
    if child_groups is not None:
        import capo_ec2.types.group_identifier_list

        out["groups"] = capo_ec2.types.group_identifier_list._deserialize_ec2_query(
            child_groups
        )
    child_interface_type = el.find("interfaceType")
    if child_interface_type is not None:
        import capo_ec2.types.network_interface_type

        out["interface_type"] = (
            capo_ec2.types.network_interface_type._deserialize_ec2_query(
                child_interface_type
            )
        )
    child_ipv6_addresses = el.find("ipv6AddressesSet")
    if child_ipv6_addresses is not None:
        import capo_ec2.types.network_interface_ipv6_addresses_list

        out["ipv6_addresses"] = (
            capo_ec2.types.network_interface_ipv6_addresses_list._deserialize_ec2_query(
                child_ipv6_addresses
            )
        )
    child_mac_address = el.find("macAddress")
    if child_mac_address is not None:
        out["mac_address"] = str(child_mac_address.text or "")
    child_network_interface_id = el.find("networkInterfaceId")
    if child_network_interface_id is not None:
        out["network_interface_id"] = str(child_network_interface_id.text or "")
    child_outpost_arn = el.find("outpostArn")
    if child_outpost_arn is not None:
        out["outpost_arn"] = str(child_outpost_arn.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_private_dns_name = el.find("privateDnsName")
    if child_private_dns_name is not None:
        out["private_dns_name"] = str(child_private_dns_name.text or "")
    child_public_dns_name = el.find("publicDnsName")
    if child_public_dns_name is not None:
        out["public_dns_name"] = str(child_public_dns_name.text or "")
    child_public_ip_dns_name_options = el.find("publicIpDnsNameOptions")
    if child_public_ip_dns_name_options is not None:
        import capo_ec2.types.public_ip_dns_name_options

        out["public_ip_dns_name_options"] = (
            capo_ec2.types.public_ip_dns_name_options._deserialize_ec2_query(
                child_public_ip_dns_name_options
            )
        )
    child_private_ip_address = el.find("privateIpAddress")
    if child_private_ip_address is not None:
        out["private_ip_address"] = str(child_private_ip_address.text or "")
    child_private_ip_addresses = el.find("privateIpAddressesSet")
    if child_private_ip_addresses is not None:
        import capo_ec2.types.network_interface_private_ip_address_list

        out["private_ip_addresses"] = (
            capo_ec2.types.network_interface_private_ip_address_list._deserialize_ec2_query(
                child_private_ip_addresses
            )
        )
    child_ipv4_prefixes = el.find("ipv4PrefixSet")
    if child_ipv4_prefixes is not None:
        import capo_ec2.types.ipv4_prefixes_list

        out["ipv4_prefixes"] = capo_ec2.types.ipv4_prefixes_list._deserialize_ec2_query(
            child_ipv4_prefixes
        )
    child_ipv6_prefixes = el.find("ipv6PrefixSet")
    if child_ipv6_prefixes is not None:
        import capo_ec2.types.ipv6_prefixes_list

        out["ipv6_prefixes"] = capo_ec2.types.ipv6_prefixes_list._deserialize_ec2_query(
            child_ipv6_prefixes
        )
    child_requester_id = el.find("requesterId")
    if child_requester_id is not None:
        out["requester_id"] = str(child_requester_id.text or "")
    child_requester_managed = el.find("requesterManaged")
    if child_requester_managed is not None:
        out["requester_managed"] = (
            child_requester_managed.text or ""
        ).lower() == "true"
    child_source_dest_check = el.find("sourceDestCheck")
    if child_source_dest_check is not None:
        out["source_dest_check"] = (
            child_source_dest_check.text or ""
        ).lower() == "true"
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.network_interface_status

        out["status"] = capo_ec2.types.network_interface_status._deserialize_ec2_query(
            child_status
        )
    child_subnet_id = el.find("subnetId")
    if child_subnet_id is not None:
        out["subnet_id"] = str(child_subnet_id.text or "")
    child_tag_set = el.find("tagSet")
    if child_tag_set is not None:
        import capo_ec2.types.tag_list

        out["tag_set"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tag_set)
    child_vpc_id = el.find("vpcId")
    if child_vpc_id is not None:
        out["vpc_id"] = str(child_vpc_id.text or "")
    child_deny_all_igw_traffic = el.find("denyAllIgwTraffic")
    if child_deny_all_igw_traffic is not None:
        out["deny_all_igw_traffic"] = (
            child_deny_all_igw_traffic.text or ""
        ).lower() == "true"
    child_ipv6_native = el.find("ipv6Native")
    if child_ipv6_native is not None:
        out["ipv6_native"] = (child_ipv6_native.text or "").lower() == "true"
    child_ipv6_address = el.find("ipv6Address")
    if child_ipv6_address is not None:
        out["ipv6_address"] = str(child_ipv6_address.text or "")
    child_operator = el.find("operator")
    if child_operator is not None:
        import capo_ec2.types.operator_response

        out["operator"] = capo_ec2.types.operator_response._deserialize_ec2_query(
            child_operator
        )
    child_associated_subnets = el.find("associatedSubnetSet")
    if child_associated_subnets is not None:
        import capo_ec2.types.associated_subnet_list

        out["associated_subnets"] = (
            capo_ec2.types.associated_subnet_list._deserialize_ec2_query(
                child_associated_subnets
            )
        )
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    return out
