"""Generated from Smithy shape ``com.amazonaws.connect#SecurityProfiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.security_profile_item

SecurityProfiles: TypeAlias = list[
    "capo_connect.types.security_profile_item.SecurityProfileItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityProfiles) -> list:
    import capo_connect.types.security_profile_item

    out: list = []
    for item in value:
        out.append(capo_connect.types.security_profile_item._serialize_json(item))
    return out
