"""Generated from Smithy shape ``com.amazonaws.ec2#RouteOrigin``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteOrigin: TypeAlias = Literal[
    "CreateRouteTable",
    "CreateRoute",
    "EnableVgwRoutePropagation",
    "Advertisement",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> RouteOrigin:
    return cast(RouteOrigin, text)


def deserialize_ec2_query(el: Element) -> RouteOrigin:
    return from_ec2_query_text(el.text or "")
