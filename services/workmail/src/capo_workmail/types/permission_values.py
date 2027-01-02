"""Generated from Smithy shape ``com.amazonaws.workmail#PermissionValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.permission_type

PermissionValues: TypeAlias = list["capo_workmail.types.permission_type.PermissionType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PermissionValues) -> list:
    import capo_workmail.types.permission_type

    out: list = []
    for item in value:
        out.append(capo_workmail.types.permission_type._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> PermissionValues:
    import capo_workmail.types.permission_type

    out: PermissionValues = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workmail.types.permission_type._deserialize_aws_json_1_1(item))
    return out
