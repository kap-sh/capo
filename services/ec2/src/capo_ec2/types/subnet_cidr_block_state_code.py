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
def _from_ec2_query_text(text: str) -> SubnetCidrBlockStateCode:
    return cast(SubnetCidrBlockStateCode, text)


def _deserialize_ec2_query(el: Element) -> SubnetCidrBlockStateCode:
    return _from_ec2_query_text(el.text or "")
