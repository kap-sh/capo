"""Generated from Smithy shape ``com.amazonaws.repostspace#RegisterAdminInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_repostspace.types.admin_id
    import capo_repostspace.types.space_id


class RegisterAdminInput(TypedDict, closed=True):
    space_id: "capo_repostspace.types.space_id.SpaceId"
    """<p>The ID of the private re:Post.</p>"""
    admin_id: "capo_repostspace.types.admin_id.AdminId"
    """<p>The ID of the administrator.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegisterAdminInput) -> dict:
    out: dict = {}
    return out
