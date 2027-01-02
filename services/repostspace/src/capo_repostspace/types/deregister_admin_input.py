"""Generated from Smithy shape ``com.amazonaws.repostspace#DeregisterAdminInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_repostspace.types.admin_id
    import capo_repostspace.types.space_id


class DeregisterAdminInput(TypedDict, closed=True):
    space_id: "capo_repostspace.types.space_id.SpaceId"
    """<p>The ID of the private re:Post to remove the admin from.</p>"""
    admin_id: "capo_repostspace.types.admin_id.AdminId"
    """<p>The ID of the admin to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeregisterAdminInput) -> dict:
    out: dict = {}
    return out
