"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityReservationType: TypeAlias = Literal[
    "default",
    "capacity-block",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CapacityReservationType:
    return cast(CapacityReservationType, text)


def _deserialize_ec2_query(el: Element) -> CapacityReservationType:
    return _from_ec2_query_text(el.text or "")
