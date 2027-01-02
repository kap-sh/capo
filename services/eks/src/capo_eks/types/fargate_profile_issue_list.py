"""Generated from Smithy shape ``com.amazonaws.eks#FargateProfileIssueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.fargate_profile_issue

FargateProfileIssueList: TypeAlias = list[
    "capo_eks.types.fargate_profile_issue.FargateProfileIssue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FargateProfileIssueList:
    import capo_eks.types.fargate_profile_issue

    out: FargateProfileIssueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.fargate_profile_issue._deserialize_json(item))
    return out
