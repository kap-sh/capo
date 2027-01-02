"""Generated from Smithy shape ``com.amazonaws.inspector2#MemberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.member

MemberList: TypeAlias = list["capo_inspector2.types.member.Member"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemberList:
    import capo_inspector2.types.member

    out: MemberList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.member._deserialize_json(item))
    return out
