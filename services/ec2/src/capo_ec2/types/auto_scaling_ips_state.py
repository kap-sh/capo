"""Generated from Smithy shape ``com.amazonaws.ec2#AutoScalingIpsState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AutoScalingIpsState: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> AutoScalingIpsState:
    return cast(AutoScalingIpsState, text)


def deserialize_ec2_query(el: Element) -> AutoScalingIpsState:
    return from_ec2_query_text(el.text or "")
