"""Generated from Smithy shape ``com.amazonaws.sesv2#IdentityInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.identity_info

IdentityInfoList: TypeAlias = list["capo_sesv2.types.identity_info.IdentityInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdentityInfoList:
    import capo_sesv2.types.identity_info

    out: IdentityInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.identity_info._deserialize_json(item))
    return out
