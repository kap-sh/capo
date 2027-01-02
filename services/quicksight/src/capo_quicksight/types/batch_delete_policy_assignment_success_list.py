"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchDeletePolicyAssignmentSuccessList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.batch_delete_policy_assignment_success

BatchDeletePolicyAssignmentSuccessList: TypeAlias = list[
    "capo_quicksight.types.batch_delete_policy_assignment_success.BatchDeletePolicyAssignmentSuccess"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchDeletePolicyAssignmentSuccessList:
    import capo_quicksight.types.batch_delete_policy_assignment_success

    out: BatchDeletePolicyAssignmentSuccessList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.batch_delete_policy_assignment_success._deserialize_json(
                item
            )
        )
    return out
