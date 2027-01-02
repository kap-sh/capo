"""Generated from Smithy shape ``com.amazonaws.ec2#ReservationType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ReservationType: TypeAlias = Literal[
    "capacity-block",
    "odcr",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ReservationType:
    return cast(ReservationType, text)


def _deserialize_ec2_query(el: Element) -> ReservationType:
    return _from_ec2_query_text(el.text or "")
