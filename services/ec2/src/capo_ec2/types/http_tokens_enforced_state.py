"""Generated from Smithy shape ``com.amazonaws.ec2#HttpTokensEnforcedState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

HttpTokensEnforcedState: TypeAlias = Literal[
    "disabled",
    "enabled",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> HttpTokensEnforcedState:
    return cast(HttpTokensEnforcedState, text)


def deserialize_ec2_query(el: Element) -> HttpTokensEnforcedState:
    return from_ec2_query_text(el.text or "")
