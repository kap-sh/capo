"""Generated from Smithy shape ``com.amazonaws.ec2#VpcBlockPublicAccessState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpcBlockPublicAccessState: TypeAlias = Literal[
    "default-state",
    "update-in-progress",
    "update-complete",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> VpcBlockPublicAccessState:
    return cast(VpcBlockPublicAccessState, text)


def deserialize_ec2_query(el: Element) -> VpcBlockPublicAccessState:
    return from_ec2_query_text(el.text or "")
