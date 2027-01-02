"""Generated from Smithy shape ``com.amazonaws.quicksight#IAMPolicyAssignmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.iam_policy_assignment_summary

IAMPolicyAssignmentSummaryList: TypeAlias = list[
    "capo_quicksight.types.iam_policy_assignment_summary.IAMPolicyAssignmentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IAMPolicyAssignmentSummaryList:
    import capo_quicksight.types.iam_policy_assignment_summary

    out: IAMPolicyAssignmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.iam_policy_assignment_summary._deserialize_json(item)
        )
    return out
