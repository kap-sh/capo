"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchPutPolicyAssignmentSuccessList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.batch_put_policy_assignment_success

BatchPutPolicyAssignmentSuccessList: TypeAlias = list[
    "capo_quicksight.types.batch_put_policy_assignment_success.BatchPutPolicyAssignmentSuccess"
]


# --- restJson1 ser/de ---
def serialize_json(value: BatchPutPolicyAssignmentSuccessList) -> list:
    import capo_quicksight.types.batch_put_policy_assignment_success

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.batch_put_policy_assignment_success.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> BatchPutPolicyAssignmentSuccessList:
    import capo_quicksight.types.batch_put_policy_assignment_success

    out: BatchPutPolicyAssignmentSuccessList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.batch_put_policy_assignment_success.deserialize_json(
                item
            )
        )
    return out
