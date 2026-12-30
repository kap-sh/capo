"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#ProfileDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rolesanywhere.types.profile_detail

ProfileDetails: TypeAlias = list[
    "capo_rolesanywhere.types.profile_detail.ProfileDetail"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ProfileDetails:
    import capo_rolesanywhere.types.profile_detail

    out: ProfileDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rolesanywhere.types.profile_detail.deserialize_json(item))
    return out
