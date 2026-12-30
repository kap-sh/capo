"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPoolCidrFailureCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPoolCidrFailureCode: TypeAlias = Literal[
    "cidr-not-available",
    "limit-exceeded",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> IpamPoolCidrFailureCode:
    return cast(IpamPoolCidrFailureCode, text)


def deserialize_ec2_query(el: Element) -> IpamPoolCidrFailureCode:
    return from_ec2_query_text(el.text or "")
