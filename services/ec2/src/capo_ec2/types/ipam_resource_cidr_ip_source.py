"""Generated from Smithy shape ``com.amazonaws.ec2#IpamResourceCidrIpSource``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamResourceCidrIpSource: TypeAlias = Literal[
    "amazon",
    "byoip",
    "none",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> IpamResourceCidrIpSource:
    return cast(IpamResourceCidrIpSource, text)


def deserialize_ec2_query(el: Element) -> IpamResourceCidrIpSource:
    return from_ec2_query_text(el.text or "")
