"""Generated from Smithy shape ``com.amazonaws.sso#RoleListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso.types.role_info

RoleListType: TypeAlias = list["capo_sso.types.role_info.RoleInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoleListType:
    import capo_sso.types.role_info

    out: RoleListType = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sso.types.role_info._deserialize_json(item))
    return out
