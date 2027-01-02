"""Generated from Smithy shape ``com.amazonaws.connect#UserProficiencyDisassociateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.user_proficiency_disassociate

UserProficiencyDisassociateList: TypeAlias = list[
    "capo_connect.types.user_proficiency_disassociate.UserProficiencyDisassociate"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UserProficiencyDisassociateList) -> list:
    import capo_connect.types.user_proficiency_disassociate

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.user_proficiency_disassociate._serialize_json(item)
        )
    return out
