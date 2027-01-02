"""Generated from Smithy shape ``com.amazonaws.repostspace#Roles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_repostspace.types.accessor_id
    import capo_repostspace.types.role_list

Roles: TypeAlias = dict[
    "capo_repostspace.types.accessor_id.AccessorId",
    "capo_repostspace.types.role_list.RoleList",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Roles:
    out: Roles = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_repostspace.types.role_list

        out[key] = capo_repostspace.types.role_list._deserialize_json(value)
    return out
