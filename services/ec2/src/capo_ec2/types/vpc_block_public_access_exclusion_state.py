"""Generated from Smithy shape ``com.amazonaws.ec2#VpcBlockPublicAccessExclusionState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpcBlockPublicAccessExclusionState: TypeAlias = Literal[
    "create-in-progress",
    "create-complete",
    "create-failed",
    "update-in-progress",
    "update-complete",
    "update-failed",
    "delete-in-progress",
    "delete-complete",
    "disable-in-progress",
    "disable-complete",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VpcBlockPublicAccessExclusionState:
    return cast(VpcBlockPublicAccessExclusionState, text)


def _deserialize_ec2_query(el: Element) -> VpcBlockPublicAccessExclusionState:
    return _from_ec2_query_text(el.text or "")
