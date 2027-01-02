"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchSecurityRequirementErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.batch_security_requirement_error

BatchSecurityRequirementErrors: TypeAlias = list[
    "capo_securityagent.types.batch_security_requirement_error.BatchSecurityRequirementError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchSecurityRequirementErrors:
    import capo_securityagent.types.batch_security_requirement_error

    out: BatchSecurityRequirementErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.batch_security_requirement_error._deserialize_json(
                item
            )
        )
    return out
