"""Generated from Smithy shape ``com.amazonaws.workmail#Permissions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.permission

Permissions: TypeAlias = list["capo_workmail.types.permission.Permission"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Permissions:
    import capo_workmail.types.permission

    out: Permissions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workmail.types.permission._deserialize_aws_json_1_1(item))
    return out
