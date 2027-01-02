"""Generated from Smithy shape ``com.amazonaws.quicksight#ActiveIAMPolicyAssignmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.active_iam_policy_assignment

ActiveIAMPolicyAssignmentList: TypeAlias = list[
    "capo_quicksight.types.active_iam_policy_assignment.ActiveIAMPolicyAssignment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActiveIAMPolicyAssignmentList:
    import capo_quicksight.types.active_iam_policy_assignment

    out: ActiveIAMPolicyAssignmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.active_iam_policy_assignment._deserialize_json(item)
        )
    return out
