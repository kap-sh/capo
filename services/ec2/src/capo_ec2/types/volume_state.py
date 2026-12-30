"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VolumeState: TypeAlias = Literal[
    "creating",
    "available",
    "in-use",
    "deleting",
    "deleted",
    "error",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> VolumeState:
    return cast(VolumeState, text)


def deserialize_ec2_query(el: Element) -> VolumeState:
    return from_ec2_query_text(el.text or "")
