"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPoolAllocationResourceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPoolAllocationResourceType: TypeAlias = Literal[
    "ipam-pool",
    "vpc",
    "ec2-public-ipv4-pool",
    "custom",
    "subnet",
    "eip",
    "anycast-ip-list",
    "virtual-edge-network-gateway-allowed-advertisement",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamPoolAllocationResourceType:
    return cast(IpamPoolAllocationResourceType, text)


def _deserialize_ec2_query(el: Element) -> IpamPoolAllocationResourceType:
    return _from_ec2_query_text(el.text or "")
