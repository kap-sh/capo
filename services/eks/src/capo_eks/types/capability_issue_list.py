"""Generated from Smithy shape ``com.amazonaws.eks#CapabilityIssueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.capability_issue

CapabilityIssueList: TypeAlias = list["capo_eks.types.capability_issue.CapabilityIssue"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CapabilityIssueList:
    import capo_eks.types.capability_issue

    out: CapabilityIssueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.capability_issue._deserialize_json(item))
    return out
