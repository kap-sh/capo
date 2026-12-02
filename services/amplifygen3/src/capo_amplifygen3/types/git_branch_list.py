"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GitBranchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_branch_summary

GitBranchList: TypeAlias = list[
    "capo_amplifygen3.types.git_branch_summary.GitBranchSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: GitBranchList) -> list:
    import capo_amplifygen3.types.git_branch_summary

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.git_branch_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> GitBranchList:
    import capo_amplifygen3.types.git_branch_summary

    out: GitBranchList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.git_branch_summary.deserialize_json(item))
    return out
