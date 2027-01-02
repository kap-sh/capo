"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateInstanceMetadataProtocolIpv6``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

LaunchTemplateInstanceMetadataProtocolIpv6: TypeAlias = Literal[
    "disabled",
    "enabled",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: LaunchTemplateInstanceMetadataProtocolIpv6) -> str:
    return value


def _from_ec2_query_text(text: str) -> LaunchTemplateInstanceMetadataProtocolIpv6:
    return cast(LaunchTemplateInstanceMetadataProtocolIpv6, text)


def _serialize_ec2_query(
    value: LaunchTemplateInstanceMetadataProtocolIpv6,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> LaunchTemplateInstanceMetadataProtocolIpv6:
    return _from_ec2_query_text(el.text or "")
