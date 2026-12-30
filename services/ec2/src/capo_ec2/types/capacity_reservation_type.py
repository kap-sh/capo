"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityReservationType: TypeAlias = Literal[
    "default",
    "capacity-block",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> CapacityReservationType:
    return cast(CapacityReservationType, text)


def deserialize_ec2_query(el: Element) -> CapacityReservationType:
    return from_ec2_query_text(el.text or "")
