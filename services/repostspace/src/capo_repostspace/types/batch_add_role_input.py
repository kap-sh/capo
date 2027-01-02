"""Generated from Smithy shape ``com.amazonaws.repostspace#BatchAddRoleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_repostspace.types.accessor_id_list
    import capo_repostspace.types.role
    import capo_repostspace.types.space_id


class BatchAddRoleInput(TypedDict, closed=True):
    space_id: "capo_repostspace.types.space_id.SpaceId"
    """<p>The unique ID of the private re:Post.</p>"""
    accessor_ids: "capo_repostspace.types.accessor_id_list.AccessorIdList"
    """<p>The user or group accessor identifiers to add the role to.</p>"""
    role: "capo_repostspace.types.role.Role"
    """<p>The role to add to the users or groups.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchAddRoleInput) -> dict:
    out: dict = {}
    import capo_repostspace.types.accessor_id_list

    out["accessorIds"] = capo_repostspace.types.accessor_id_list._serialize_json(
        value["accessor_ids"]
    )
    import capo_repostspace.types.role

    out["role"] = capo_repostspace.types.role._serialize_json(value["role"])
    return out
