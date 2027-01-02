"""Generated from Smithy shape ``com.amazonaws.ec2#IpamAddressHistoryResourceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamAddressHistoryResourceType: TypeAlias = Literal[
    "eip",
    "vpc",
    "subnet",
    "network-interface",
    "instance",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamAddressHistoryResourceType:
    return cast(IpamAddressHistoryResourceType, text)


def _deserialize_ec2_query(el: Element) -> IpamAddressHistoryResourceType:
    return _from_ec2_query_text(el.text or "")
