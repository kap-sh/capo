"""Generated from Smithy shape ``com.amazonaws.ec2#RouteState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteState: TypeAlias = Literal[
    "active",
    "blackhole",
    "filtered",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> RouteState:
    return cast(RouteState, text)


def _deserialize_ec2_query(el: Element) -> RouteState:
    return _from_ec2_query_text(el.text or "")
