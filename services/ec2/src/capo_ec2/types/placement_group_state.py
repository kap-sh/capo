"""Generated from Smithy shape ``com.amazonaws.ec2#PlacementGroupState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

PlacementGroupState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> PlacementGroupState:
    return cast(PlacementGroupState, text)


def deserialize_ec2_query(el: Element) -> PlacementGroupState:
    return from_ec2_query_text(el.text or "")
