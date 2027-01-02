"""Generated from Smithy shape ``com.amazonaws.inspector#NetworkInterface``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.ipv6_addresses
    import capo_inspector.types.private_ip_addresses
    import capo_inspector.types.security_groups
    import capo_inspector.types.text


class NetworkInterface(TypedDict, closed=True):
    network_interface_id: NotRequired["capo_inspector.types.text.Text"]
    """<p>The ID of the network interface.</p>"""
    subnet_id: NotRequired["capo_inspector.types.text.Text"]
    """<p>The ID of a subnet associated with the network interface.</p>"""
    vpc_id: NotRequired["capo_inspector.types.text.Text"]
    """<p>The ID of a VPC associated with the network interface.</p>"""
    private_dns_name: NotRequired["capo_inspector.types.text.Text"]
    """<p>The name of a private DNS associated with the network interface.</p>"""
    private_ip_address: NotRequired["capo_inspector.types.text.Text"]
    """<p>The private IP address associated with the network interface.</p>"""
    private_ip_addresses: NotRequired[
        "capo_inspector.types.private_ip_addresses.PrivateIpAddresses"
    ]
    """<p>A list of the private IP addresses associated with the network interface. Includes the privateDnsName and privateIpAddress.</p>"""
    public_dns_name: NotRequired["capo_inspector.types.text.Text"]
    """<p>The name of a public DNS associated with the network interface.</p>"""
    public_ip: NotRequired["capo_inspector.types.text.Text"]
    """<p>The public IP address from which the network interface is reachable.</p>"""
    ipv6_addresses: NotRequired["capo_inspector.types.ipv6_addresses.Ipv6Addresses"]
    """<p>The IP addresses associated with the network interface.</p>"""
    security_groups: NotRequired["capo_inspector.types.security_groups.SecurityGroups"]
    """<p>A list of the security groups associated with the network interface. Includes the groupId and groupName.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NetworkInterface:
    out: NetworkInterface = {}  # type: ignore[typeddict-item]
    if data.get("networkInterfaceId") is not None:
        out["network_interface_id"] = data["networkInterfaceId"]
    if data.get("subnetId") is not None:
        out["subnet_id"] = data["subnetId"]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("privateDnsName") is not None:
        out["private_dns_name"] = data["privateDnsName"]
    if data.get("privateIpAddress") is not None:
        out["private_ip_address"] = data["privateIpAddress"]
    if data.get("privateIpAddresses") is not None:
        import capo_inspector.types.private_ip_addresses

        out["private_ip_addresses"] = (
            capo_inspector.types.private_ip_addresses._deserialize_aws_json_1_1(
                data["privateIpAddresses"]
            )
        )
    if data.get("publicDnsName") is not None:
        out["public_dns_name"] = data["publicDnsName"]
    if data.get("publicIp") is not None:
        out["public_ip"] = data["publicIp"]
    if data.get("ipv6Addresses") is not None:
        import capo_inspector.types.ipv6_addresses

        out["ipv6_addresses"] = (
            capo_inspector.types.ipv6_addresses._deserialize_aws_json_1_1(
                data["ipv6Addresses"]
            )
        )
    if data.get("securityGroups") is not None:
        import capo_inspector.types.security_groups

        out["security_groups"] = (
            capo_inspector.types.security_groups._deserialize_aws_json_1_1(
                data["securityGroups"]
            )
        )
    return out
