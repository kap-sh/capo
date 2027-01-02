"""Generated from Smithy shape ``com.amazonaws.finspacedata#DeletePermissionGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.permission_group_id


class DeletePermissionGroupResponse(TypedDict, closed=True):
    permission_group_id: NotRequired[
        "capo_finspace_data.types.permission_group_id.PermissionGroupId"
    ]
    """<p>The unique identifier for the deleted permission group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeletePermissionGroupResponse:
    out: DeletePermissionGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("permissionGroupId") is not None:
        out["permission_group_id"] = data["permissionGroupId"]
    return out
