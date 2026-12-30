"""Generated from Smithy shape ``com.amazonaws.ec2#SubnetState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SubnetState: TypeAlias = Literal[
    "pending",
    "available",
    "unavailable",
    "failed",
    "failed-insufficient-capacity",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> SubnetState:
    return cast(SubnetState, text)


def deserialize_ec2_query(el: Element) -> SubnetState:
    return from_ec2_query_text(el.text or "")
