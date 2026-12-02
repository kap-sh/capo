"""Generated from Smithy shape ``com.amazonaws.athena#CapacityAssignmentsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.capacity_assignment

CapacityAssignmentsList: TypeAlias = list[
    "capo_athena.types.capacity_assignment.CapacityAssignment"
]


# --- restJson1 ser/de ---
def serialize_json(value: CapacityAssignmentsList) -> list:
    import capo_athena.types.capacity_assignment

    out: list = []
    for item in value:
        out.append(capo_athena.types.capacity_assignment.serialize_json(item))
    return out


def deserialize_json(data: list) -> CapacityAssignmentsList:
    import capo_athena.types.capacity_assignment

    out: CapacityAssignmentsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.capacity_assignment.deserialize_json(item))
    return out
