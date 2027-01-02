"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateFlowPermissionsInputRevokePermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.permission

UpdateFlowPermissionsInputRevokePermissionsList: TypeAlias = list[
    "capo_quicksight.types.permission.Permission"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateFlowPermissionsInputRevokePermissionsList) -> list:
    import capo_quicksight.types.permission

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.permission._serialize_json(item))
    return out
