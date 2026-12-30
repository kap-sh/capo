"""Generated from Smithy shape ``com.amazonaws.ec2#SecondarySubnetState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondarySubnetState: TypeAlias = Literal[
    "create-in-progress",
    "create-complete",
    "create-failed",
    "delete-in-progress",
    "delete-complete",
    "delete-failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> SecondarySubnetState:
    return cast(SecondarySubnetState, text)


def deserialize_ec2_query(el: Element) -> SecondarySubnetState:
    return from_ec2_query_text(el.text or "")
