"""Generated from Smithy shape ``com.amazonaws.ec2#AvailabilityZoneOptInStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AvailabilityZoneOptInStatus: TypeAlias = Literal[
    "opt-in-not-required",
    "opted-in",
    "not-opted-in",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AvailabilityZoneOptInStatus:
    return cast(AvailabilityZoneOptInStatus, text)


def _deserialize_ec2_query(el: Element) -> AvailabilityZoneOptInStatus:
    return _from_ec2_query_text(el.text or "")
