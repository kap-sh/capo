"""Generated from Smithy shape ``com.amazonaws.securityhub#CustomizableProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.security_control_property

CustomizableProperties: TypeAlias = list[
    "capo_securityhub.types.security_control_property.SecurityControlProperty"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomizableProperties:
    import capo_securityhub.types.security_control_property

    out: CustomizableProperties = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.security_control_property._deserialize_json(item)
        )
    return out
