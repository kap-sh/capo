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
def _from_ec2_query_text(text: str) -> RouteServerEndpointState:
    return cast(RouteServerEndpointState, text)


def _deserialize_ec2_query(el: Element) -> RouteServerEndpointState:
    return _from_ec2_query_text(el.text or "")
