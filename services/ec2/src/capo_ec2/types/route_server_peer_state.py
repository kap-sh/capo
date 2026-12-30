"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerPeerState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerPeerState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
    "deleted",
    "failing",
    "failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> RouteServerPeerState:
    return cast(RouteServerPeerState, text)


def deserialize_ec2_query(el: Element) -> RouteServerPeerState:
    return from_ec2_query_text(el.text or "")
