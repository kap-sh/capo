"""Generated from Smithy shape ``com.amazonaws.finspace#KxUserList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_user

KxUserList: TypeAlias = list["capo_finspace.types.kx_user.KxUser"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KxUserList:
    import capo_finspace.types.kx_user

    out: KxUserList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.kx_user._deserialize_json(item))
    return out
