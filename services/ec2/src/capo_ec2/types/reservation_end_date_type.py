"""Generated from Smithy shape ``com.amazonaws.ec2#ReservationEndDateType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ReservationEndDateType: TypeAlias = Literal[
    "limited",
    "unlimited",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ReservationEndDateType:
    return cast(ReservationEndDateType, text)


def _deserialize_ec2_query(el: Element) -> ReservationEndDateType:
    return _from_ec2_query_text(el.text or "")
