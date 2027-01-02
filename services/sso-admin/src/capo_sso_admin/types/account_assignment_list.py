"""Generated from Smithy shape ``com.amazonaws.ssoadmin#AccountAssignmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.account_assignment

AccountAssignmentList: TypeAlias = list[
    "capo_sso_admin.types.account_assignment.AccountAssignment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AccountAssignmentList:
    import capo_sso_admin.types.account_assignment

    out: AccountAssignmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sso_admin.types.account_assignment._deserialize_aws_json_1_1(item)
        )
    return out
