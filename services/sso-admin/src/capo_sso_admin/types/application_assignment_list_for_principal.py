"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ApplicationAssignmentListForPrincipal``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.application_assignment_for_principal

ApplicationAssignmentListForPrincipal: TypeAlias = list[
    "capo_sso_admin.types.application_assignment_for_principal.ApplicationAssignmentForPrincipal"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationAssignmentListForPrincipal:
    import capo_sso_admin.types.application_assignment_for_principal

    out: ApplicationAssignmentListForPrincipal = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sso_admin.types.application_assignment_for_principal._deserialize_aws_json_1_1(
                item
            )
        )
    return out
