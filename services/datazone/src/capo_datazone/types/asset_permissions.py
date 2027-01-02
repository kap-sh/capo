"""Generated from Smithy shape ``com.amazonaws.datazone#AssetPermissions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.asset_permission

AssetPermissions: TypeAlias = list[
    "capo_datazone.types.asset_permission.AssetPermission"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetPermissions) -> list:
    import capo_datazone.types.asset_permission

    out: list = []
    for item in value:
        out.append(capo_datazone.types.asset_permission._serialize_json(item))
    return out
