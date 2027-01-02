"""Generated from Smithy shape ``com.amazonaws.ssoadmin#PermissionSetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.permission_set_arn

PermissionSetList: TypeAlias = list[
    "capo_sso_admin.types.permission_set_arn.PermissionSetArn"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PermissionSetList:
    return [item for item in data if item is not None]
