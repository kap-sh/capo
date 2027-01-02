"""Generated from Smithy shape ``com.amazonaws.qapps#PermissionsInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.permission_input

PermissionsInputList: TypeAlias = list[
    "capo_qapps.types.permission_input.PermissionInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionsInputList) -> list:
    import capo_qapps.types.permission_input

    out: list = []
    for item in value:
        out.append(capo_qapps.types.permission_input._serialize_json(item))
    return out
