"""Generated from Smithy shape ``com.amazonaws.finspacedata#AssociateUserToPermissionGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.client_token
    import capo_finspace_data.types.permission_group_id
    import capo_finspace_data.types.user_id


class AssociateUserToPermissionGroupRequest(TypedDict, closed=True):
    permission_group_id: (
        "capo_finspace_data.types.permission_group_id.PermissionGroupId"
    )
    """<p>The unique identifier for the permission group.</p>"""
    user_id: "capo_finspace_data.types.user_id.UserId"
    """<p>The unique identifier for the user.</p>"""
    client_token: NotRequired["capo_finspace_data.types.client_token.ClientToken"]
    """<p>A token that ensures idempotency. This token expires in 10 minutes.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssociateUserToPermissionGroupRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> AssociateUserToPermissionGroupRequest:
    out: AssociateUserToPermissionGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("permissionGroupId") is not None:
        out["permission_group_id"] = data["permissionGroupId"]
    else:
        out["permission_group_id"] = ""
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
