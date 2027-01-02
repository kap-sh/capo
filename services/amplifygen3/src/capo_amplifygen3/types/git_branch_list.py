"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GitBranchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_branch_summary

GitBranchList: TypeAlias = list[
    "capo_amplifygen3.types.git_branch_summary.GitBranchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GitBranchList:
    import capo_amplifygen3.types.git_branch_summary

    out: GitBranchList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.git_branch_summary._deserialize_json(item))
    return out
