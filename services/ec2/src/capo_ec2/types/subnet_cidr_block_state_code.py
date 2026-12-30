"""Generated from Smithy shape ``com.amazonaws.ec2#SubnetCidrBlockStateCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SubnetCidrBlockStateCode: TypeAlias = Literal[
    "associating",
    "associated",
    "disassociating",
    "disassociated",
    "failing",
    "failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> SubnetCidrBlockStateCode:
    return cast(SubnetCidrBlockStateCode, text)


def deserialize_ec2_query(el: Element) -> SubnetCidrBlockStateCode:
    return from_ec2_query_text(el.text or "")
