"""Generated from Smithy shape ``com.amazonaws.securityhub#SecurityControls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.security_control

SecurityControls: TypeAlias = list[
    "capo_securityhub.types.security_control.SecurityControl"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SecurityControls:
    import capo_securityhub.types.security_control

    out: SecurityControls = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.security_control.deserialize_json(item))
    return out
