"""Generated from Smithy shape ``com.amazonaws.securityhub#SecurityControlDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.security_control_definition

SecurityControlDefinitions: TypeAlias = list[
    "capo_securityhub.types.security_control_definition.SecurityControlDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SecurityControlDefinitions:
    import capo_securityhub.types.security_control_definition

    out: SecurityControlDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.security_control_definition._deserialize_json(item)
        )
    return out
