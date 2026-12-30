"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondaryNetworkAclAssociationState: TypeAlias = Literal[
    "create-in-progress",
    "create-complete",
    "create-failed",
    "update-in-progress",
    "update-complete",
    "update-failed",
    "delete-in-progress",
    "delete-complete",
    "delete-failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> SecondaryNetworkAclAssociationState:
    return cast(SecondaryNetworkAclAssociationState, text)


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclAssociationState:
    return from_ec2_query_text(el.text or "")
