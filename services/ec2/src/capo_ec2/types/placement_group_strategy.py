"""Generated from Smithy shape ``com.amazonaws.ec2#PlacementGroupStrategy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

PlacementGroupStrategy: TypeAlias = Literal[
    "cluster",
    "partition",
    "spread",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> PlacementGroupStrategy:
    return cast(PlacementGroupStrategy, text)


def _deserialize_ec2_query(el: Element) -> PlacementGroupStrategy:
    return _from_ec2_query_text(el.text or "")
