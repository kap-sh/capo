"""Generated from Smithy shape ``com.amazonaws.finspacedata#PermissionGroupParams``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.permission_group_id
    import capo_finspace_data.types.resource_permissions_list


class PermissionGroupParams(TypedDict, closed=True):
    permission_group_id: NotRequired[
        "capo_finspace_data.types.permission_group_id.PermissionGroupId"
    ]
    """<p>The unique identifier for the <code>PermissionGroup</code>.</p>"""
    dataset_permissions: NotRequired[
        "capo_finspace_data.types.resource_permissions_list.ResourcePermissionsList"
    ]
    """<p>List of resource permissions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionGroupParams) -> dict:
    out: dict = {}
    if "permission_group_id" in value:
        out["permissionGroupId"] = value["permission_group_id"]
    if "dataset_permissions" in value:
        import capo_finspace_data.types.resource_permissions_list

        out["datasetPermissions"] = (
            capo_finspace_data.types.resource_permissions_list._serialize_json(
                value["dataset_permissions"]
            )
        )
    return out
