"""Generated from Smithy shape ``com.amazonaws.datazone#ProjectMembershipAssignments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.project_membership_assignment

ProjectMembershipAssignments: TypeAlias = list[
    "capo_datazone.types.project_membership_assignment.ProjectMembershipAssignment"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProjectMembershipAssignments) -> list:
    import capo_datazone.types.project_membership_assignment

    out: list = []
    for item in value:
        out.append(
            capo_datazone.types.project_membership_assignment._serialize_json(item)
        )
    return out
