"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ApplicationAssignmentsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.application_assignment

ApplicationAssignmentsList: TypeAlias = list[
    "capo_sso_admin.types.application_assignment.ApplicationAssignment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationAssignmentsList:
    import capo_sso_admin.types.application_assignment

    out: ApplicationAssignmentsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sso_admin.types.application_assignment._deserialize_aws_json_1_1(item)
        )
    return out
