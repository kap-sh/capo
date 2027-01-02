"""Generated from Smithy shape ``com.amazonaws.guardduty#Ec2NetworkInterface``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.ipv6_addresses
    import capo_guardduty.types.private_ip_addresses
    import capo_guardduty.types.security_groups
    import capo_guardduty.types.string


class Ec2NetworkInterface(TypedDict, closed=True):
    ipv6_addresses: NotRequired["capo_guardduty.types.ipv6_addresses.Ipv6Addresses"]
    """<p>A list of IPv6 addresses for the Amazon EC2 instance.</p>"""
    private_ip_addresses: NotRequired[
        "capo_guardduty.types.private_ip_addresses.PrivateIpAddresses"
    ]
    """<p>Other private IP address information of the Amazon EC2 instance.</p>"""
    public_ip: NotRequired["capo_guardduty.types.string.String"]
    """<p>The public IP address of the Amazon EC2 instance.</p>"""
    security_groups: NotRequired["capo_guardduty.types.security_groups.SecurityGroups"]
    """<p>The security groups associated with the Amazon EC2 instance.</p>"""
    sub_net_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The subnet ID of the Amazon EC2 instance.</p>"""
    vpc_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The VPC ID of the Amazon EC2 instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Ec2NetworkInterface:
    out: Ec2NetworkInterface = {}  # type: ignore[typeddict-item]
    if data.get("ipv6Addresses") is not None:
        import capo_guardduty.types.ipv6_addresses

        out["ipv6_addresses"] = capo_guardduty.types.ipv6_addresses._deserialize_json(
            data["ipv6Addresses"]
        )
    if data.get("privateIpAddresses") is not None:
        import capo_guardduty.types.private_ip_addresses

        out["private_ip_addresses"] = (
            capo_guardduty.types.private_ip_addresses._deserialize_json(
                data["privateIpAddresses"]
            )
        )
    if data.get("publicIp") is not None:
        out["public_ip"] = data["publicIp"]
    if data.get("securityGroups") is not None:
        import capo_guardduty.types.security_groups

        out["security_groups"] = capo_guardduty.types.security_groups._deserialize_json(
            data["securityGroups"]
        )
    if data.get("subNetId") is not None:
        out["sub_net_id"] = data["subNetId"]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    return out


def _redact_sensitive(value: Ec2NetworkInterface) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "private_ip_addresses" in value:
        import capo_guardduty.types.private_ip_addresses

        out["private_ip_addresses"] = (
            capo_guardduty.types.private_ip_addresses._redact_sensitive(
                value["private_ip_addresses"]
            )
        )
    return out
