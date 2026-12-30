"""Generated from Smithy shape ``com.amazonaws.mpa#AdditionalSecurityRequirements``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.additional_security_requirement

AdditionalSecurityRequirements: TypeAlias = list[
    "capo_mpa.types.additional_security_requirement.AdditionalSecurityRequirement"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AdditionalSecurityRequirements:
    import capo_mpa.types.additional_security_requirement

    out: AdditionalSecurityRequirements = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mpa.types.additional_security_requirement.deserialize_json(item)
        )
    return out
