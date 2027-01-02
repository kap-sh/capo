"""Generated from Smithy shape ``com.amazonaws.connect#SecurityProfiles100``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.security_profile_item

SecurityProfiles100: TypeAlias = list[
    "capo_connect.types.security_profile_item.SecurityProfileItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SecurityProfiles100:
    import capo_connect.types.security_profile_item

    out: SecurityProfiles100 = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.security_profile_item._deserialize_json(item))
    return out
