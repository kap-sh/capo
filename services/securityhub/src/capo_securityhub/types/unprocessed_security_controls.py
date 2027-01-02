"""Generated from Smithy shape ``com.amazonaws.securityhub#UnprocessedSecurityControls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.unprocessed_security_control

UnprocessedSecurityControls: TypeAlias = list[
    "capo_securityhub.types.unprocessed_security_control.UnprocessedSecurityControl"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedSecurityControls:
    import capo_securityhub.types.unprocessed_security_control

    out: UnprocessedSecurityControls = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.unprocessed_security_control._deserialize_json(item)
        )
    return out
