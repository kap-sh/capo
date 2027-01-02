"""Generated from Smithy shape ``com.amazonaws.finspacedata#CreatePermissionGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.permission_group_id


class CreatePermissionGroupResponse(TypedDict, closed=True):
    permission_group_id: NotRequired[
        "capo_finspace_data.types.permission_group_id.PermissionGroupId"
    ]
    """<p>The unique identifier for the permission group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePermissionGroupResponse:
    out: CreatePermissionGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("permissionGroupId") is not None:
        out["permission_group_id"] = data["permissionGroupId"]
    return out
