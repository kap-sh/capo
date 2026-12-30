"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerPersistRoutesState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerPersistRoutesState: TypeAlias = Literal[
    "enabling",
    "enabled",
    "resetting",
    "disabling",
    "disabled",
    "modifying",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> RouteServerPersistRoutesState:
    return cast(RouteServerPersistRoutesState, text)


def deserialize_ec2_query(el: Element) -> RouteServerPersistRoutesState:
    return from_ec2_query_text(el.text or "")
