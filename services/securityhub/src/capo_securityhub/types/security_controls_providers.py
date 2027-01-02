"""Generated from Smithy shape ``com.amazonaws.securityhub#SecurityControlsProviders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.security_controls_provider

SecurityControlsProviders: TypeAlias = list[
    "capo_securityhub.types.security_controls_provider.SecurityControlsProvider"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityControlsProviders) -> list:
    import capo_securityhub.types.security_controls_provider

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.security_controls_provider._serialize_json(item)
        )
    return out
