"""Generated from Smithy shape ``com.amazonaws.eks#AddonIssueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.addon_issue

AddonIssueList: TypeAlias = list["capo_eks.types.addon_issue.AddonIssue"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AddonIssueList:
    import capo_eks.types.addon_issue

    out: AddonIssueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.addon_issue._deserialize_json(item))
    return out
