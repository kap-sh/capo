"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerBfdState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerBfdState: TypeAlias = Literal[
    "up",
    "down",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> RouteServerBfdState:
    return cast(RouteServerBfdState, text)


def deserialize_ec2_query(el: Element) -> RouteServerBfdState:
    return from_ec2_query_text(el.text or "")
