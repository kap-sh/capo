"""Generated from Smithy shape ``com.amazonaws.ec2#AvailabilityZoneState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AvailabilityZoneState: TypeAlias = Literal[
    "available",
    "information",
    "impaired",
    "unavailable",
    "constrained",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> AvailabilityZoneState:
    return cast(AvailabilityZoneState, text)


def deserialize_ec2_query(el: Element) -> AvailabilityZoneState:
    return from_ec2_query_text(el.text or "")
