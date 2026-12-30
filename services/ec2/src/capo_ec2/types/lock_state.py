"""Generated from Smithy shape ``com.amazonaws.ec2#LockState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

LockState: TypeAlias = Literal[
    "compliance",
    "governance",
    "compliance-cooloff",
    "expired",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> LockState:
    return cast(LockState, text)


def deserialize_ec2_query(el: Element) -> LockState:
    return from_ec2_query_text(el.text or "")
