"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#OutOfSyncReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.firewall_sync_reason
    import capo_network_security_manager.types.policy_firewall_type

OutOfSyncReasons: TypeAlias = dict[
    "capo_network_security_manager.types.policy_firewall_type.PolicyFirewallType",
    "capo_network_security_manager.types.firewall_sync_reason.FirewallSyncReason",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OutOfSyncReasons:
    out: OutOfSyncReasons = {}
    for key, value in data.items():
        import capo_network_security_manager.types.policy_firewall_type

        if value is None:
            continue
        import capo_network_security_manager.types.firewall_sync_reason

        out[
            capo_network_security_manager.types.policy_firewall_type._deserialize_json(
                key
            )
        ] = capo_network_security_manager.types.firewall_sync_reason._deserialize_json(
            value
        )
    return out
