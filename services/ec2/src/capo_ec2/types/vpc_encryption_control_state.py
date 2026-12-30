"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEncryptionControlState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpcEncryptionControlState: TypeAlias = Literal[
    "enforce-in-progress",
    "monitor-in-progress",
    "enforce-failed",
    "monitor-failed",
    "deleting",
    "deleted",
    "available",
    "creating",
    "delete-failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> VpcEncryptionControlState:
    return cast(VpcEncryptionControlState, text)


def deserialize_ec2_query(el: Element) -> VpcEncryptionControlState:
    return from_ec2_query_text(el.text or "")
