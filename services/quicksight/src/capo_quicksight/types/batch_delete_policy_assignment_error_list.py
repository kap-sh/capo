"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchDeletePolicyAssignmentErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.batch_delete_policy_assignment_error

BatchDeletePolicyAssignmentErrorList: TypeAlias = list[
    "capo_quicksight.types.batch_delete_policy_assignment_error.BatchDeletePolicyAssignmentError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchDeletePolicyAssignmentErrorList:
    import capo_quicksight.types.batch_delete_policy_assignment_error

    out: BatchDeletePolicyAssignmentErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.batch_delete_policy_assignment_error._deserialize_json(
                item
            )
        )
    return out
