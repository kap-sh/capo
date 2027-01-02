"""Generated from Smithy shape ``com.amazonaws.ec2#IpamScopeType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamScopeType: TypeAlias = Literal[
    "public",
    "private",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamScopeType:
    return cast(IpamScopeType, text)


def _deserialize_ec2_query(el: Element) -> IpamScopeType:
    return _from_ec2_query_text(el.text or "")
