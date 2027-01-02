"""Generated from Smithy shape ``com.amazonaws.securityagent#CreateSecurityRequirementEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.create_security_requirement_entry

CreateSecurityRequirementEntryList: TypeAlias = list[
    "capo_securityagent.types.create_security_requirement_entry.CreateSecurityRequirementEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSecurityRequirementEntryList) -> list:
    import capo_securityagent.types.create_security_requirement_entry

    out: list = []
    for item in value:
        out.append(
            capo_securityagent.types.create_security_requirement_entry._serialize_json(
                item
            )
        )
    return out
