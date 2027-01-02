"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplatePrivateDnsNameOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.hostname_type


class LaunchTemplatePrivateDnsNameOptionsRequest(TypedDict, closed=True):
    hostname_type: NotRequired["capo_ec2.types.hostname_type.HostnameType"]
    """<p>The type of hostname for Amazon EC2 instances. For IPv4 only subnets, an instance DNS name must be based on the instance IPv4 address. For IPv6 native subnets, an instance DNS name must be based on the instance ID. For dual-stack subnets, you can specify whether DNS names use the instance IPv4 address or the instance ID.</p>"""
    enable_resource_name_dns_a_record: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to respond to DNS queries for instance hostnames with DNS A records.</p>"""
    enable_resource_name_dns_aaaa_record: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplatePrivateDnsNameOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "hostname_type" in value:
        import capo_ec2.types.hostname_type

        capo_ec2.types.hostname_type._serialize_ec2_query(
            value["hostname_type"], pairs, f"{key_prefix}HostnameType"
        )
    if "enable_resource_name_dns_a_record" in value:
        pairs.append(
            (
                f"{key_prefix}EnableResourceNameDnsARecord",
                "true" if value["enable_resource_name_dns_a_record"] else "false",
            )
        )
    if "enable_resource_name_dns_aaaa_record" in value:
        pairs.append(
            (
                f"{key_prefix}EnableResourceNameDnsAAAARecord",
                "true" if value["enable_resource_name_dns_aaaa_record"] else "false",
            )
        )
