"""Generated from Smithy shape ``com.amazonaws.vpclattice#TargetGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.target_group_summary

TargetGroupList: TypeAlias = list[
    "capo_vpc_lattice.types.target_group_summary.TargetGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TargetGroupList:
    import capo_vpc_lattice.types.target_group_summary

    out: TargetGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_vpc_lattice.types.target_group_summary._deserialize_json(item))
    return out
