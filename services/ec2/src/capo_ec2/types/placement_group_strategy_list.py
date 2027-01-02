"""Generated from Smithy shape ``com.amazonaws.ec2#PlacementGroupStrategyList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.placement_group_strategy

PlacementGroupStrategyList: TypeAlias = list[
    "capo_ec2.types.placement_group_strategy.PlacementGroupStrategy"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PlacementGroupStrategyList:
    import capo_ec2.types.placement_group_strategy

    out: PlacementGroupStrategyList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.placement_group_strategy._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> PlacementGroupStrategyList:
    import capo_ec2.types.placement_group_strategy

    out: PlacementGroupStrategyList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.placement_group_strategy._deserialize_ec2_query(child)
        )
    return out
