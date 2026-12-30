"""Generated from Smithy shape ``com.amazonaws.ec2#IpamOverlapStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamOverlapStatus: TypeAlias = Literal[
    "overlapping",
    "nonoverlapping",
    "ignored",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> IpamOverlapStatus:
    return cast(IpamOverlapStatus, text)


def deserialize_ec2_query(el: Element) -> IpamOverlapStatus:
    return from_ec2_query_text(el.text or "")
