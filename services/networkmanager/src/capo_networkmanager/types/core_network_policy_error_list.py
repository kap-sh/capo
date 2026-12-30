"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkPolicyErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_policy_error

CoreNetworkPolicyErrorList: TypeAlias = list[
    "capo_networkmanager.types.core_network_policy_error.CoreNetworkPolicyError"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CoreNetworkPolicyErrorList:
    import capo_networkmanager.types.core_network_policy_error

    out: CoreNetworkPolicyErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.core_network_policy_error.deserialize_json(item)
        )
    return out
