"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerBfdState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerBfdState: TypeAlias = Literal[
    "up",
    "down",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> RouteServerBfdState:
    return cast(RouteServerBfdState, text)


def _deserialize_ec2_query(el: Element) -> RouteServerBfdState:
    return _from_ec2_query_text(el.text or "")
