"""Generated from Smithy shape ``com.amazonaws.ec2#MoveStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

MoveStatus: TypeAlias = Literal[
    "movingToVpc",
    "restoringToClassic",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> MoveStatus:
    return cast(MoveStatus, text)


def deserialize_ec2_query(el: Element) -> MoveStatus:
    return from_ec2_query_text(el.text or "")
