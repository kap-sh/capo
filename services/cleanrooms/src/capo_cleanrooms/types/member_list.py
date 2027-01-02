"""Generated from Smithy shape ``com.amazonaws.cleanrooms#MemberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.member_specification

MemberList: TypeAlias = list[
    "capo_cleanrooms.types.member_specification.MemberSpecification"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MemberList) -> list:
    import capo_cleanrooms.types.member_specification

    out: list = []
    for item in value:
        out.append(capo_cleanrooms.types.member_specification._serialize_json(item))
    return out
