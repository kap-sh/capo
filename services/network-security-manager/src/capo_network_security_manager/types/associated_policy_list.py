"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#AssociatedPolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.associated_policy

AssociatedPolicyList: TypeAlias = list[
    "capo_network_security_manager.types.associated_policy.AssociatedPolicy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedPolicyList:
    import capo_network_security_manager.types.associated_policy

    out: AssociatedPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.associated_policy._deserialize_json(
                item
            )
        )
    return out
