"""Generated from Smithy shape ``com.amazonaws.repostspace#RoleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_repostspace.types.role

RoleList: TypeAlias = list["capo_repostspace.types.role.Role"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoleList:
    import capo_repostspace.types.role

    out: RoleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_repostspace.types.role._deserialize_json(item))
    return out
