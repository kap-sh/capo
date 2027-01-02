"""Generated from Smithy shape ``com.amazonaws.eks#IssueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.issue

IssueList: TypeAlias = list["capo_eks.types.issue.Issue"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IssueList:
    import capo_eks.types.issue

    out: IssueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.issue._deserialize_json(item))
    return out
