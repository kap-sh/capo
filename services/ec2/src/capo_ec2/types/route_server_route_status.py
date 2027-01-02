"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerRouteStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerRouteStatus: TypeAlias = Literal[
    "in-rib",
    "in-fib",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> RouteServerRouteStatus:
    return cast(RouteServerRouteStatus, text)


def _deserialize_ec2_query(el: Element) -> RouteServerRouteStatus:
    return _from_ec2_query_text(el.text or "")
