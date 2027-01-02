"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchPutPolicyAssignmentErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.batch_put_policy_assignment_error

BatchPutPolicyAssignmentErrorList: TypeAlias = list[
    "capo_quicksight.types.batch_put_policy_assignment_error.BatchPutPolicyAssignmentError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchPutPolicyAssignmentErrorList:
    import capo_quicksight.types.batch_put_policy_assignment_error

    out: BatchPutPolicyAssignmentErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.batch_put_policy_assignment_error._deserialize_json(
                item
            )
        )
    return out
