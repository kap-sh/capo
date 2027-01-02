"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchCreateSecurityRequirementResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.batch_create_security_requirement_result

BatchCreateSecurityRequirementResultList: TypeAlias = list[
    "capo_securityagent.types.batch_create_security_requirement_result.BatchCreateSecurityRequirementResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchCreateSecurityRequirementResultList:
    import capo_securityagent.types.batch_create_security_requirement_result

    out: BatchCreateSecurityRequirementResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.batch_create_security_requirement_result._deserialize_json(
                item
            )
        )
    return out
