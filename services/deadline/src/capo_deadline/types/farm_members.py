"""Generated from Smithy shape ``com.amazonaws.deadline#FarmMembers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.farm_member

FarmMembers: TypeAlias = list["capo_deadline.types.farm_member.FarmMember"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FarmMembers:
    import capo_deadline.types.farm_member

    out: FarmMembers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.farm_member._deserialize_json(item))
    return out
