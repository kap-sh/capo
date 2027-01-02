"""Generated from Smithy shape ``com.amazonaws.ec2#VpcState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpcState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VpcState:
    return cast(VpcState, text)


def _deserialize_ec2_query(el: Element) -> VpcState:
    return _from_ec2_query_text(el.text or "")
