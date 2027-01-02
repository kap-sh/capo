"""Generated from Smithy shape ``com.amazonaws.directoryservice#DirectoryConnectSettingsDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.availability_zones
    import capo_directory_service.types.ip_addrs
    import capo_directory_service.types.ip_v6_addrs
    import capo_directory_service.types.security_group_id
    import capo_directory_service.types.subnet_ids
    import capo_directory_service.types.user_name
    import capo_directory_service.types.vpc_id


class DirectoryConnectSettingsDescription(TypedDict, closed=True):
    vpc_id: NotRequired["capo_directory_service.types.vpc_id.VpcId"]
    """<p>The identifier of the VPC that the AD Connector is in.</p>"""
    subnet_ids: NotRequired["capo_directory_service.types.subnet_ids.SubnetIds"]
    """<p>A list of subnet identifiers in the VPC that the AD Connector is in.</p>"""
    customer_user_name: NotRequired["capo_directory_service.types.user_name.UserName"]
    """<p>The user name of the service account in your self-managed directory.</p>"""
    security_group_id: NotRequired[
        "capo_directory_service.types.security_group_id.SecurityGroupId"
    ]
    """<p>The security group identifier for the AD Connector directory.</p>"""
    availability_zones: NotRequired[
        "capo_directory_service.types.availability_zones.AvailabilityZones"
    ]
    """<p>The Availability Zones that the directory is in.</p>"""
    connect_ips: NotRequired["capo_directory_service.types.ip_addrs.IpAddrs"]
    """<p>The IP addresses of the AD Connector servers.</p>"""
    connect_ips_v6: NotRequired["capo_directory_service.types.ip_v6_addrs.IpV6Addrs"]
    """<p>The IPv6 addresses of the AD Connector servers.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DirectoryConnectSettingsDescription:
    out: DirectoryConnectSettingsDescription = {}  # type: ignore[typeddict-item]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("SubnetIds") is not None:
        import capo_directory_service.types.subnet_ids

        out["subnet_ids"] = (
            capo_directory_service.types.subnet_ids._deserialize_aws_json_1_1(
                data["SubnetIds"]
            )
        )
    if data.get("CustomerUserName") is not None:
        out["customer_user_name"] = data["CustomerUserName"]
    if data.get("SecurityGroupId") is not None:
        out["security_group_id"] = data["SecurityGroupId"]
    if data.get("AvailabilityZones") is not None:
        import capo_directory_service.types.availability_zones

        out["availability_zones"] = (
            capo_directory_service.types.availability_zones._deserialize_aws_json_1_1(
                data["AvailabilityZones"]
            )
        )
    if data.get("ConnectIps") is not None:
        import capo_directory_service.types.ip_addrs

        out["connect_ips"] = (
            capo_directory_service.types.ip_addrs._deserialize_aws_json_1_1(
                data["ConnectIps"]
            )
        )
    if data.get("ConnectIpsV6") is not None:
        import capo_directory_service.types.ip_v6_addrs

        out["connect_ips_v6"] = (
            capo_directory_service.types.ip_v6_addrs._deserialize_aws_json_1_1(
                data["ConnectIpsV6"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DirectoryConnectSettingsDescription:
    out: DirectoryConnectSettingsDescription = {}  # type: ignore[typeddict-item]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("SubnetIds") is not None:
        import capo_directory_service.types.subnet_ids

        out["subnet_ids"] = capo_directory_service.types.subnet_ids._deserialize_cbor(
            data["SubnetIds"]
        )
    if data.get("CustomerUserName") is not None:
        out["customer_user_name"] = data["CustomerUserName"]
    if data.get("SecurityGroupId") is not None:
        out["security_group_id"] = data["SecurityGroupId"]
    if data.get("AvailabilityZones") is not None:
        import capo_directory_service.types.availability_zones

        out["availability_zones"] = (
            capo_directory_service.types.availability_zones._deserialize_cbor(
                data["AvailabilityZones"]
            )
        )
    if data.get("ConnectIps") is not None:
        import capo_directory_service.types.ip_addrs

        out["connect_ips"] = capo_directory_service.types.ip_addrs._deserialize_cbor(
            data["ConnectIps"]
        )
    if data.get("ConnectIpsV6") is not None:
        import capo_directory_service.types.ip_v6_addrs

        out["connect_ips_v6"] = (
            capo_directory_service.types.ip_v6_addrs._deserialize_cbor(
                data["ConnectIpsV6"]
            )
        )
    return out
