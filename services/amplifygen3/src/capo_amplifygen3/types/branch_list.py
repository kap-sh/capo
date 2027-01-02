"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BranchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.branch_summary

BranchList: TypeAlias = list["capo_amplifygen3.types.branch_summary.BranchSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BranchList:
    import capo_amplifygen3.types.branch_summary

    out: BranchList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.branch_summary._deserialize_json(item))
    return out
