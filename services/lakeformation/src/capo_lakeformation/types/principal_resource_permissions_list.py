"""Generated from Smithy shape ``com.amazonaws.lakeformation#PrincipalResourcePermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.principal_resource_permissions

PrincipalResourcePermissionsList: TypeAlias = list[
    "capo_lakeformation.types.principal_resource_permissions.PrincipalResourcePermissions"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrincipalResourcePermissionsList:
    import capo_lakeformation.types.principal_resource_permissions

    out: PrincipalResourcePermissionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lakeformation.types.principal_resource_permissions._deserialize_json(
                item
            )
        )
    return out
