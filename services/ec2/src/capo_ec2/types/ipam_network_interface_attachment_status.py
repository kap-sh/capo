"""Generated from Smithy shape ``com.amazonaws.ec2#IpamNetworkInterfaceAttachmentStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamNetworkInterfaceAttachmentStatus: TypeAlias = Literal[
    "available",
    "in-use",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamNetworkInterfaceAttachmentStatus:
    return cast(IpamNetworkInterfaceAttachmentStatus, text)


def _deserialize_ec2_query(el: Element) -> IpamNetworkInterfaceAttachmentStatus:
    return _from_ec2_query_text(el.text or "")
