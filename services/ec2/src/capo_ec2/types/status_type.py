"""Generated from Smithy shape ``com.amazonaws.ec2#StatusType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

StatusType: TypeAlias = Literal[
    "passed",
    "failed",
    "insufficient-data",
    "initializing",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> StatusType:
    return cast(StatusType, text)


def deserialize_ec2_query(el: Element) -> StatusType:
    return from_ec2_query_text(el.text or "")
