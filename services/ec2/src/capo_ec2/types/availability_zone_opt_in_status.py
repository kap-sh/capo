"""Generated from Smithy shape ``com.amazonaws.ec2#AvailabilityZoneOptInStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AvailabilityZoneOptInStatus: TypeAlias = Literal[
    "opt-in-not-required",
    "opted-in",
    "not-opted-in",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> AvailabilityZoneOptInStatus:
    return cast(AvailabilityZoneOptInStatus, text)


def deserialize_ec2_query(el: Element) -> AvailabilityZoneOptInStatus:
    return from_ec2_query_text(el.text or "")
