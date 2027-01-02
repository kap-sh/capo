"""Generated from Smithy shape ``com.amazonaws.eks#ClusterIssueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.cluster_issue

ClusterIssueList: TypeAlias = list["capo_eks.types.cluster_issue.ClusterIssue"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ClusterIssueList:
    import capo_eks.types.cluster_issue

    out: ClusterIssueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.cluster_issue._deserialize_json(item))
    return out
