"""Generated from Smithy shape ``com.amazonaws.ec2#VpcCidrBlockStateCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpcCidrBlockStateCode: TypeAlias = Literal[
    "associating",
    "associated",
    "disassociating",
    "disassociated",
    "failing",
    "failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VpcCidrBlockStateCode:
    return cast(VpcCidrBlockStateCode, text)


def _deserialize_ec2_query(el: Element) -> VpcCidrBlockStateCode:
    return _from_ec2_query_text(el.text or "")
