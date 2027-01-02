"""Generated from Smithy shape ``com.amazonaws.vpclattice#TargetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.target_summary

TargetSummaryList: TypeAlias = list[
    "capo_vpc_lattice.types.target_summary.TargetSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TargetSummaryList:
    import capo_vpc_lattice.types.target_summary

    out: TargetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_vpc_lattice.types.target_summary._deserialize_json(item))
    return out
