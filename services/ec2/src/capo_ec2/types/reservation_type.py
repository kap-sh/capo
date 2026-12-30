"""Generated from Smithy shape ``com.amazonaws.ec2#ReservationType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ReservationType: TypeAlias = Literal[
    "capacity-block",
    "odcr",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> ReservationType:
    return cast(ReservationType, text)


def deserialize_ec2_query(el: Element) -> ReservationType:
    return from_ec2_query_text(el.text or "")
