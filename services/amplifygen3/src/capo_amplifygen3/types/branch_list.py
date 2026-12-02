"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BranchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.branch_summary

BranchList: TypeAlias = list["capo_amplifygen3.types.branch_summary.BranchSummary"]


# --- restJson1 ser/de ---
def serialize_json(value: BranchList) -> list:
    import capo_amplifygen3.types.branch_summary

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.branch_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> BranchList:
    import capo_amplifygen3.types.branch_summary

    out: BranchList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.branch_summary.deserialize_json(item))
    return out
