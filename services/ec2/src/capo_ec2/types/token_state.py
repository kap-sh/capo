"""Generated from Smithy shape ``com.amazonaws.ec2#TokenState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TokenState: TypeAlias = Literal[
    "valid",
    "expired",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> TokenState:
    return cast(TokenState, text)


def deserialize_ec2_query(el: Element) -> TokenState:
    return from_ec2_query_text(el.text or "")
