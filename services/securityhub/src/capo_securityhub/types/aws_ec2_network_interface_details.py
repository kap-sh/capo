"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2NetworkInterfaceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ec2_network_interface_attachment
    import capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_list
    import capo_securityhub.types.aws_ec2_network_interface_private_ip_address_list
    import capo_securityhub.types.aws_ec2_network_interface_security_group_list
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string


class AwsEc2NetworkInterfaceDetails(TypedDict, closed=True):
    attachment: NotRequired[
        "capo_securityhub.types.aws_ec2_network_interface_attachment.AwsEc2NetworkInterfaceAttachment"
    ]
    """<p>The network interface attachment.</p>"""
    network_interface_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ID of the network interface.</p>"""
    security_groups: NotRequired[
        "capo_securityhub.types.aws_ec2_network_interface_security_group_list.AwsEc2NetworkInterfaceSecurityGroupList"
    ]
    """<p>Security groups for the network interface.</p>"""
    source_dest_check: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Indicates whether traffic to or from the instance is validated.</p>"""
    ip_v6_addresses: NotRequired[
        "capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_list.AwsEc2NetworkInterfaceIpV6AddressList"
    ]
    """<p>The IPv6 addresses associated with the network interface.</p>"""
    private_ip_addresses: NotRequired[
        "capo_securityhub.types.aws_ec2_network_interface_private_ip_address_list.AwsEc2NetworkInterfacePrivateIpAddressList"
    ]
    """<p>The private IPv4 addresses associated with the network interface.</p>"""
    public_dns_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The public DNS name of the network interface.</p>"""
    public_ip: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The address of the Elastic IP address bound to the network interface.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2NetworkInterfaceDetails) -> dict:
    out: dict = {}
    if "attachment" in value:
        import capo_securityhub.types.aws_ec2_network_interface_attachment

        out["Attachment"] = (
            capo_securityhub.types.aws_ec2_network_interface_attachment._serialize_json(
                value["attachment"]
            )
        )
    if "network_interface_id" in value:
        out["NetworkInterfaceId"] = value["network_interface_id"]
    if "security_groups" in value:
        import capo_securityhub.types.aws_ec2_network_interface_security_group_list

        out["SecurityGroups"] = (
            capo_securityhub.types.aws_ec2_network_interface_security_group_list._serialize_json(
                value["security_groups"]
            )
        )
    if "source_dest_check" in value:
        out["SourceDestCheck"] = value["source_dest_check"]
    if "ip_v6_addresses" in value:
        import capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_list

        out["IpV6Addresses"] = (
            capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_list._serialize_json(
                value["ip_v6_addresses"]
            )
        )
    if "private_ip_addresses" in value:
        import capo_securityhub.types.aws_ec2_network_interface_private_ip_address_list

        out["PrivateIpAddresses"] = (
            capo_securityhub.types.aws_ec2_network_interface_private_ip_address_list._serialize_json(
                value["private_ip_addresses"]
            )
        )
    if "public_dns_name" in value:
        out["PublicDnsName"] = value["public_dns_name"]
    if "public_ip" in value:
        out["PublicIp"] = value["public_ip"]
    return out


def _deserialize_json(data: dict) -> AwsEc2NetworkInterfaceDetails:
    out: AwsEc2NetworkInterfaceDetails = {}  # type: ignore[typeddict-item]
    if data.get("Attachment") is not None:
        import capo_securityhub.types.aws_ec2_network_interface_attachment

        out["attachment"] = (
            capo_securityhub.types.aws_ec2_network_interface_attachment._deserialize_json(
                data["Attachment"]
            )
        )
    if data.get("NetworkInterfaceId") is not None:
        out["network_interface_id"] = data["NetworkInterfaceId"]
    if data.get("SecurityGroups") is not None:
        import capo_securityhub.types.aws_ec2_network_interface_security_group_list

        out["security_groups"] = (
            capo_securityhub.types.aws_ec2_network_interface_security_group_list._deserialize_json(
                data["SecurityGroups"]
            )
        )
    if data.get("SourceDestCheck") is not None:
        out["source_dest_check"] = data["SourceDestCheck"]
    if data.get("IpV6Addresses") is not None:
        import capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_list

        out["ip_v6_addresses"] = (
            capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_list._deserialize_json(
                data["IpV6Addresses"]
            )
        )
    if data.get("PrivateIpAddresses") is not None:
        import capo_securityhub.types.aws_ec2_network_interface_private_ip_address_list

        out["private_ip_addresses"] = (
            capo_securityhub.types.aws_ec2_network_interface_private_ip_address_list._deserialize_json(
                data["PrivateIpAddresses"]
            )
        )
    if data.get("PublicDnsName") is not None:
        out["public_dns_name"] = data["PublicDnsName"]
    if data.get("PublicIp") is not None:
        out["public_ip"] = data["PublicIp"]
    return out
