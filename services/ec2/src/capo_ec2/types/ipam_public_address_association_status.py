"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPublicAddressAssociationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPublicAddressAssociationStatus: TypeAlias = Literal[
    "associated",
    "disassociated",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> IpamPublicAddressAssociationStatus:
    return cast(IpamPublicAddressAssociationStatus, text)


def deserialize_ec2_query(el: Element) -> IpamPublicAddressAssociationStatus:
    return from_ec2_query_text(el.text or "")
