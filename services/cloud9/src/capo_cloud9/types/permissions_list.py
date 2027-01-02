"""Generated from Smithy shape ``com.amazonaws.cloud9#PermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloud9.types.permissions

PermissionsList: TypeAlias = list["capo_cloud9.types.permissions.Permissions"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PermissionsList) -> list:
    import capo_cloud9.types.permissions

    out: list = []
    for item in value:
        out.append(capo_cloud9.types.permissions._serialize_aws_json_1_1(item))
    return out
