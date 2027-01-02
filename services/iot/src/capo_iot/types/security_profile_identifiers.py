"""Generated from Smithy shape ``com.amazonaws.iot#SecurityProfileIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.security_profile_identifier

SecurityProfileIdentifiers: TypeAlias = list[
    "capo_iot.types.security_profile_identifier.SecurityProfileIdentifier"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SecurityProfileIdentifiers:
    import capo_iot.types.security_profile_identifier

    out: SecurityProfileIdentifiers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.security_profile_identifier._deserialize_json(item))
    return out
