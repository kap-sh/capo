"""Generated from Smithy shape ``com.amazonaws.vpclattice#WeightedTargetGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.weighted_target_group

WeightedTargetGroupList: TypeAlias = list[
    "capo_vpc_lattice.types.weighted_target_group.WeightedTargetGroup"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WeightedTargetGroupList) -> list:
    import capo_vpc_lattice.types.weighted_target_group

    out: list = []
    for item in value:
        out.append(capo_vpc_lattice.types.weighted_target_group._serialize_json(item))
    return out


def _deserialize_json(data: list) -> WeightedTargetGroupList:
    import capo_vpc_lattice.types.weighted_target_group

    out: WeightedTargetGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_vpc_lattice.types.weighted_target_group._deserialize_json(item))
    return out
