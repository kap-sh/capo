"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationLaunchStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityReservationLaunchStatus: TypeAlias = Literal[
    "launchable",
    "unlaunchable",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CapacityReservationLaunchStatus:
    return cast(CapacityReservationLaunchStatus, text)


def _deserialize_ec2_query(el: Element) -> CapacityReservationLaunchStatus:
    return _from_ec2_query_text(el.text or "")
