"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerPropagationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerPropagationState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> RouteServerPropagationState:
    return cast(RouteServerPropagationState, text)


def _deserialize_ec2_query(el: Element) -> RouteServerPropagationState:
    return _from_ec2_query_text(el.text or "")
