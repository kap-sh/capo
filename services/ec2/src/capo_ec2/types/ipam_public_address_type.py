"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPublicAddressType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPublicAddressType: TypeAlias = Literal[
    "service-managed-ip",
    "service-managed-byoip",
    "amazon-owned-eip",
    "amazon-owned-contig",
    "byoip",
    "ec2-public-ip",
    "anycast-ip-list-ip",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamPublicAddressType:
    return cast(IpamPublicAddressType, text)


def _deserialize_ec2_query(el: Element) -> IpamPublicAddressType:
    return _from_ec2_query_text(el.text or "")
