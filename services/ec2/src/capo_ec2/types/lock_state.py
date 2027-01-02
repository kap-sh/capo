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
def _from_ec2_query_text(text: str) -> LockState:
    return cast(LockState, text)


def _deserialize_ec2_query(el: Element) -> LockState:
    return _from_ec2_query_text(el.text or "")
