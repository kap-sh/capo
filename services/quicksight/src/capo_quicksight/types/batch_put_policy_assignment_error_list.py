"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchPutPolicyAssignmentErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.batch_put_policy_assignment_error

BatchPutPolicyAssignmentErrorList: TypeAlias = list[
    "capo_quicksight.types.batch_put_policy_assignment_error.BatchPutPolicyAssignmentError"
]


# --- restJson1 ser/de ---
def serialize_json(value: BatchPutPolicyAssignmentErrorList) -> list:
    import capo_quicksight.types.batch_put_policy_assignment_error

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.batch_put_policy_assignment_error.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> BatchPutPolicyAssignmentErrorList:
    import capo_quicksight.types.batch_put_policy_assignment_error

    out: BatchPutPolicyAssignmentErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.batch_put_policy_assignment_error.deserialize_json(
                item
            )
        )
    return out
