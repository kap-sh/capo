"""Generated from Smithy shape ``com.amazonaws.glue#PrincipalPermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.principal_permissions

PrincipalPermissionsList: TypeAlias = list[
    "capo_glue.types.principal_permissions.PrincipalPermissions"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PrincipalPermissionsList) -> list:
    import capo_glue.types.principal_permissions

    out: list = []
    for item in value:
        out.append(capo_glue.types.principal_permissions._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> PrincipalPermissionsList:
    import capo_glue.types.principal_permissions

    out: PrincipalPermissionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.principal_permissions._deserialize_aws_json_1_1(item)
        )
    return out
