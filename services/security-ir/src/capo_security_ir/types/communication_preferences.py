"""Generated from Smithy shape ``com.amazonaws.securityir#CommunicationPreferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.communication_type

CommunicationPreferences: TypeAlias = list[
    "capo_security_ir.types.communication_type.CommunicationType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CommunicationPreferences) -> list:
    import capo_security_ir.types.communication_type

    out: list = []
    for item in value:
        out.append(capo_security_ir.types.communication_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CommunicationPreferences:
    import capo_security_ir.types.communication_type

    out: CommunicationPreferences = []
    for item in data:
        if item is None:
            continue
        out.append(capo_security_ir.types.communication_type._deserialize_json(item))
    return out
