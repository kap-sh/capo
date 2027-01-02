"""Generated from Smithy shape ``com.amazonaws.securityhub#MemberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.member

MemberList: TypeAlias = list["capo_securityhub.types.member.Member"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemberList:
    import capo_securityhub.types.member

    out: MemberList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.member._deserialize_json(item))
    return out
