"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkPolicyVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_policy_version

CoreNetworkPolicyVersionList: TypeAlias = list[
    "capo_networkmanager.types.core_network_policy_version.CoreNetworkPolicyVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CoreNetworkPolicyVersionList:
    import capo_networkmanager.types.core_network_policy_version

    out: CoreNetworkPolicyVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.core_network_policy_version._deserialize_json(
                item
            )
        )
    return out
