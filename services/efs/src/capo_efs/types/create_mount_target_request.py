"""Generated from Smithy shape ``com.amazonaws.efs#CreateMountTargetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.file_system_id
    import capo_efs.types.ip_address
    import capo_efs.types.ip_address_type
    import capo_efs.types.ipv6_address
    import capo_efs.types.security_groups
    import capo_efs.types.subnet_id


class CreateMountTargetRequest(TypedDict, closed=True):
    file_system_id: "capo_efs.types.file_system_id.FileSystemId"
    """<p>The ID of the file system for which to create the mount target.</p>"""
    subnet_id: "capo_efs.types.subnet_id.SubnetId"
    """<p>The ID of the subnet to add the mount target in. For One Zone file systems, use the subnet that is associated with the file system's Availability Zone. The subnet type must be the same type as the <code>IpAddressType</code>.</p>"""
    ip_address: NotRequired["capo_efs.types.ip_address.IpAddress"]
    """<p>If the <code>IpAddressType</code> for the mount target is IPv4 ( <code>IPV4_ONLY</code> or <code>DUAL_STACK</code>), then specify the IPv4 address to use. If you do not specify an <code>IpAddress</code>, then Amazon EFS selects an unused IP address from the subnet specified for <code>SubnetId</code>.</p>"""
    ipv6_address: NotRequired["capo_efs.types.ipv6_address.Ipv6Address"]
    """<p>If the <code>IPAddressType</code> for the mount target is IPv6 (<code>IPV6_ONLY</code> or <code>DUAL_STACK</code>), then specify the IPv6 address to use. If you do not specify an <code>Ipv6Address</code>, then Amazon EFS selects an unused IP address from the subnet specified for <code>SubnetId</code>.</p>"""
    ip_address_type: NotRequired["capo_efs.types.ip_address_type.IpAddressType"]
    """<p>The IP address type for the mount target. The possible values are <code>IPV4_ONLY</code> (only IPv4 addresses), <code>IPV6_ONLY</code> (only IPv6 addresses), and <code>DUAL_STACK</code> (dual-stack, both IPv4 and IPv6 addresses). If you don’t specify an <code>IpAddressType</code>, then <code>IPV4_ONLY</code> is used.</p> <note> <p>The <code>IPAddressType</code> must match the IP type of the subnet. Additionally, the <code>IPAddressType</code> parameter overrides the value set as the default IP address for the subnet in the VPC. For example, if the <code>IPAddressType</code> is <code>IPV4_ONLY</code> and <code>AssignIpv6AddressOnCreation</code> is <code>true</code>, then IPv4 is used for the mount target. For more information, see <a href="https://docs.aws.amazon.com/vpc/latest/userguide/subnet-public-ip.html">Modify the IP addressing attributes of your subnet</a>.</p> </note>"""
    security_groups: NotRequired["capo_efs.types.security_groups.SecurityGroups"]
    """<p>VPC security group IDs, of the form <code>sg-xxxxxxxx</code>. These must be for the same VPC as the subnet specified. The maximum number of security groups depends on account quota. For more information, see <a href="https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html">Amazon VPC Quotas</a> in the <i>Amazon VPC User Guide</i> (see the <b>Security Groups</b> table). If you don't specify a security group, then Amazon EFS uses the default security group for the subnet's VPC.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateMountTargetRequest) -> dict:
    out: dict = {}
    out["FileSystemId"] = value["file_system_id"]
    out["SubnetId"] = value["subnet_id"]
    if "ip_address" in value:
        out["IpAddress"] = value["ip_address"]
    if "ipv6_address" in value:
        out["Ipv6Address"] = value["ipv6_address"]
    if "ip_address_type" in value:
        import capo_efs.types.ip_address_type

        out["IpAddressType"] = capo_efs.types.ip_address_type.serialize_json(
            value["ip_address_type"]
        )
    if "security_groups" in value:
        import capo_efs.types.security_groups

        out["SecurityGroups"] = capo_efs.types.security_groups.serialize_json(
            value["security_groups"]
        )
    return out


def deserialize_json(data: dict) -> CreateMountTargetRequest:
    out: CreateMountTargetRequest = {}  # type: ignore[typeddict-item]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    else:
        out["file_system_id"] = ""
    if data.get("SubnetId") is not None:
        out["subnet_id"] = data["SubnetId"]
    else:
        out["subnet_id"] = ""
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("Ipv6Address") is not None:
        out["ipv6_address"] = data["Ipv6Address"]
    if data.get("IpAddressType") is not None:
        import capo_efs.types.ip_address_type

        out["ip_address_type"] = capo_efs.types.ip_address_type.deserialize_json(
            data["IpAddressType"]
        )
    if data.get("SecurityGroups") is not None:
        import capo_efs.types.security_groups

        out["security_groups"] = capo_efs.types.security_groups.deserialize_json(
            data["SecurityGroups"]
        )
    return out
