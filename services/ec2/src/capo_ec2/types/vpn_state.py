"""Generated from Smithy shape ``com.amazonaws.ec2#VpnState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpnState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> VpnState:
    return cast(VpnState, text)


def deserialize_ec2_query(el: Element) -> VpnState:
    return from_ec2_query_text(el.text or "")
