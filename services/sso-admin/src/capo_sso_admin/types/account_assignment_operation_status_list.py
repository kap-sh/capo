"""Generated from Smithy shape ``com.amazonaws.ssoadmin#AccountAssignmentOperationStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.account_assignment_operation_status_metadata

AccountAssignmentOperationStatusList: TypeAlias = list[
    "capo_sso_admin.types.account_assignment_operation_status_metadata.AccountAssignmentOperationStatusMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AccountAssignmentOperationStatusList:
    import capo_sso_admin.types.account_assignment_operation_status_metadata

    out: AccountAssignmentOperationStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sso_admin.types.account_assignment_operation_status_metadata._deserialize_aws_json_1_1(
                item
            )
        )
    return out
