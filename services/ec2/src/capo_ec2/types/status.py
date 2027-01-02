"""Generated from Smithy shape ``com.amazonaws.ec2#Status``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

Status: TypeAlias = Literal[
    "MoveInProgress",
    "InVpc",
    "InClassic",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> Status:
    return cast(Status, text)


def _deserialize_ec2_query(el: Element) -> Status:
    return _from_ec2_query_text(el.text or "")
