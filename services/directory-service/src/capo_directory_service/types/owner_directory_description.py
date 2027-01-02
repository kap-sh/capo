"""Generated from Smithy shape ``com.amazonaws.directoryservice#OwnerDirectoryDescription``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.customer_id
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.directory_vpc_settings_description
    import capo_directory_service.types.dns_ip_addrs
    import capo_directory_service.types.dns_ipv6_addrs
    import capo_directory_service.types.network_type
    import capo_directory_service.types.radius_settings
    import capo_directory_service.types.radius_status


class OwnerDirectoryDescription(TypedDict, closed=True):
    directory_id: NotRequired["capo_directory_service.types.directory_id.DirectoryId"]
    """<p>Identifier of the Managed Microsoft AD directory in the directory owner account.</p>"""
    account_id: NotRequired["capo_directory_service.types.customer_id.CustomerId"]
    """<p>Identifier of the directory owner account.</p>"""
    dns_ip_addrs: NotRequired["capo_directory_service.types.dns_ip_addrs.DnsIpAddrs"]
    """<p>IP address of the directory’s domain controllers.</p>"""
    dns_ipv6_addrs: NotRequired[
        "capo_directory_service.types.dns_ipv6_addrs.DnsIpv6Addrs"
    ]
    """<p>IPv6 addresses of the directory’s domain controllers.</p>"""
    vpc_settings: NotRequired[
        "capo_directory_service.types.directory_vpc_settings_description.DirectoryVpcSettingsDescription"
    ]
    """<p>Information about the VPC settings for the directory.</p>"""
    radius_settings: NotRequired[
        "capo_directory_service.types.radius_settings.RadiusSettings"
    ]
    """<p>Information about the <a>RadiusSettings</a> object server configuration.</p>"""
    radius_status: NotRequired[
        "capo_directory_service.types.radius_status.RadiusStatus"
    ]
    """<p>The status of the RADIUS server.</p>"""
    network_type: NotRequired["capo_directory_service.types.network_type.NetworkType"]
    """<p>Network type of the directory in the directory owner account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OwnerDirectoryDescription:
    out: OwnerDirectoryDescription = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("DnsIpAddrs") is not None:
        import capo_directory_service.types.dns_ip_addrs

        out["dns_ip_addrs"] = (
            capo_directory_service.types.dns_ip_addrs._deserialize_aws_json_1_1(
                data["DnsIpAddrs"]
            )
        )
    if data.get("DnsIpv6Addrs") is not None:
        import capo_directory_service.types.dns_ipv6_addrs

        out["dns_ipv6_addrs"] = (
            capo_directory_service.types.dns_ipv6_addrs._deserialize_aws_json_1_1(
                data["DnsIpv6Addrs"]
            )
        )
    if data.get("VpcSettings") is not None:
        import capo_directory_service.types.directory_vpc_settings_description

        out["vpc_settings"] = (
            capo_directory_service.types.directory_vpc_settings_description._deserialize_aws_json_1_1(
                data["VpcSettings"]
            )
        )
    if data.get("RadiusSettings") is not None:
        import capo_directory_service.types.radius_settings

        out["radius_settings"] = (
            capo_directory_service.types.radius_settings._deserialize_aws_json_1_1(
                data["RadiusSettings"]
            )
        )
    if data.get("RadiusStatus") is not None:
        import capo_directory_service.types.radius_status

        out["radius_status"] = (
            capo_directory_service.types.radius_status._deserialize_aws_json_1_1(
                data["RadiusStatus"]
            )
        )
    if data.get("NetworkType") is not None:
        import capo_directory_service.types.network_type

        out["network_type"] = (
            capo_directory_service.types.network_type._deserialize_aws_json_1_1(
                data["NetworkType"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> OwnerDirectoryDescription:
    out: OwnerDirectoryDescription = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("DnsIpAddrs") is not None:
        import capo_directory_service.types.dns_ip_addrs

        out["dns_ip_addrs"] = (
            capo_directory_service.types.dns_ip_addrs._deserialize_cbor(
                data["DnsIpAddrs"]
            )
        )
    if data.get("DnsIpv6Addrs") is not None:
        import capo_directory_service.types.dns_ipv6_addrs

        out["dns_ipv6_addrs"] = (
            capo_directory_service.types.dns_ipv6_addrs._deserialize_cbor(
                data["DnsIpv6Addrs"]
            )
        )
    if data.get("VpcSettings") is not None:
        import capo_directory_service.types.directory_vpc_settings_description

        out["vpc_settings"] = (
            capo_directory_service.types.directory_vpc_settings_description._deserialize_cbor(
                data["VpcSettings"]
            )
        )
    if data.get("RadiusSettings") is not None:
        import capo_directory_service.types.radius_settings

        out["radius_settings"] = (
            capo_directory_service.types.radius_settings._deserialize_cbor(
                data["RadiusSettings"]
            )
        )
    if data.get("RadiusStatus") is not None:
        import capo_directory_service.types.radius_status

        out["radius_status"] = (
            capo_directory_service.types.radius_status._deserialize_cbor(
                data["RadiusStatus"]
            )
        )
    if data.get("NetworkType") is not None:
        import capo_directory_service.types.network_type

        out["network_type"] = (
            capo_directory_service.types.network_type._deserialize_cbor(
                data["NetworkType"]
            )
        )
    return out


def _redact_sensitive(value: OwnerDirectoryDescription) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "radius_settings" in value:
        import capo_directory_service.types.radius_settings

        out["radius_settings"] = (
            capo_directory_service.types.radius_settings._redact_sensitive(
                value["radius_settings"]
            )
        )
    return out
