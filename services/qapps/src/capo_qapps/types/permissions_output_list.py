"""Generated from Smithy shape ``com.amazonaws.qapps#PermissionsOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.permission_output

PermissionsOutputList: TypeAlias = list[
    "capo_qapps.types.permission_output.PermissionOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PermissionsOutputList:
    import capo_qapps.types.permission_output

    out: PermissionsOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qapps.types.permission_output._deserialize_json(item))
    return out
