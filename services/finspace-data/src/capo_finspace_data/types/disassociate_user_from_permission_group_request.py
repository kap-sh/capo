"""Generated from Smithy shape ``com.amazonaws.finspacedata#DisassociateUserFromPermissionGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.client_token
    import capo_finspace_data.types.permission_group_id
    import capo_finspace_data.types.user_id


class DisassociateUserFromPermissionGroupRequest(TypedDict, closed=True):
    permission_group_id: (
        "capo_finspace_data.types.permission_group_id.PermissionGroupId"
    )
    """<p>The unique identifier for the permission group.</p>"""
    user_id: "capo_finspace_data.types.user_id.UserId"
    """<p>The unique identifier for the user.</p>"""
    client_token: NotRequired["capo_finspace_data.types.client_token.ClientToken"]
    """<p>A token that ensures idempotency. This token expires in 10 minutes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateUserFromPermissionGroupRequest) -> dict:
    out: dict = {}
    return out
