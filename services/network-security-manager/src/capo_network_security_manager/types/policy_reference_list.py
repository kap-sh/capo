"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#PolicyReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.policy_reference

PolicyReferenceList: TypeAlias = list[
    "capo_network_security_manager.types.policy_reference.PolicyReference"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyReferenceList) -> list:
    import capo_network_security_manager.types.policy_reference

    out: list = []
    for item in value:
        out.append(
            capo_network_security_manager.types.policy_reference._serialize_json(item)
        )
    return out
