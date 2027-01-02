"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchPutPolicyAssignmentByPolicyRequestAssignmentsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.put_assignment_entry

BatchPutPolicyAssignmentByPolicyRequestAssignmentsList: TypeAlias = list[
    "capo_quicksight.types.put_assignment_entry.PutAssignmentEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: BatchPutPolicyAssignmentByPolicyRequestAssignmentsList,
) -> list:
    import capo_quicksight.types.put_assignment_entry

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.put_assignment_entry._serialize_json(item))
    return out
