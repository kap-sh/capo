"""Generated from Smithy shape ``com.amazonaws.chime#MemberErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.member_error

MemberErrorList: TypeAlias = list["capo_chime.types.member_error.MemberError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemberErrorList:
    import capo_chime.types.member_error

    out: MemberErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.member_error._deserialize_json(item))
    return out
