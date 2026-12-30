"""Generated from Smithy shape ``com.amazonaws.ec2#IpamScopeType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamScopeType: TypeAlias = Literal[
    "public",
    "private",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> IpamScopeType:
    return cast(IpamScopeType, text)


def deserialize_ec2_query(el: Element) -> IpamScopeType:
    return from_ec2_query_text(el.text or "")
