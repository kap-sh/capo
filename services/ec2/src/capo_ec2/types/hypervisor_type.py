"""Generated from Smithy shape ``com.amazonaws.ec2#HypervisorType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

HypervisorType: TypeAlias = Literal[
    "ovm",
    "xen",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> HypervisorType:
    return cast(HypervisorType, text)


def deserialize_ec2_query(el: Element) -> HypervisorType:
    return from_ec2_query_text(el.text or "")
