"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerEndpointState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerEndpointState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
    "deleted",
    "failing",
    "failed",
    "delete-failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> RouteServerEndpointState:
    return cast(RouteServerEndpointState, text)


def deserialize_ec2_query(el: Element) -> RouteServerEndpointState:
    return from_ec2_query_text(el.text or "")
