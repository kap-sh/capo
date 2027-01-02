"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerBgpState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerBgpState: TypeAlias = Literal[
    "up",
    "down",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> RouteServerBgpState:
    return cast(RouteServerBgpState, text)


def _deserialize_ec2_query(el: Element) -> RouteServerBgpState:
    return _from_ec2_query_text(el.text or "")
