"""Generated from Smithy shape ``com.amazonaws.finspacedata#UpdatePermissionGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.permission_group_id


class UpdatePermissionGroupResponse(TypedDict, closed=True):
    permission_group_id: NotRequired[
        "capo_finspace_data.types.permission_group_id.PermissionGroupId"
    ]
    """<p>The unique identifier for the updated permission group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdatePermissionGroupResponse:
    out: UpdatePermissionGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("permissionGroupId") is not None:
        out["permission_group_id"] = data["permissionGroupId"]
    return out
