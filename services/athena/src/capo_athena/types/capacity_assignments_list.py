"""Generated from Smithy shape ``com.amazonaws.athena#CapacityAssignmentsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.capacity_assignment

CapacityAssignmentsList: TypeAlias = list[
    "capo_athena.types.capacity_assignment.CapacityAssignment"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CapacityAssignmentsList) -> list:
    import capo_athena.types.capacity_assignment

    out: list = []
    for item in value:
        out.append(capo_athena.types.capacity_assignment._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CapacityAssignmentsList:
    import capo_athena.types.capacity_assignment

    out: CapacityAssignmentsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.capacity_assignment._deserialize_json(item))
    return out
