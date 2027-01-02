"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#ResourceConflictList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.resource_conflict

ResourceConflictList: TypeAlias = list[
    "capo_verifiedpermissions.types.resource_conflict.ResourceConflict"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ResourceConflictList:
    import capo_verifiedpermissions.types.resource_conflict

    out: ResourceConflictList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_verifiedpermissions.types.resource_conflict._deserialize_aws_json_1_0(
                item
            )
        )
    return out
