"""Generated from Smithy shape ``com.amazonaws.iot#SecurityProfileTargets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.security_profile_target

SecurityProfileTargets: TypeAlias = list[
    "capo_iot.types.security_profile_target.SecurityProfileTarget"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SecurityProfileTargets:
    import capo_iot.types.security_profile_target

    out: SecurityProfileTargets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.security_profile_target._deserialize_json(item))
    return out
