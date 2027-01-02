"""Generated from Smithy shape ``com.amazonaws.networkfirewall#SyncStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.availability_zone
    import capo_network_firewall.types.sync_state

SyncStates: TypeAlias = dict[
    "capo_network_firewall.types.availability_zone.AvailabilityZone",
    "capo_network_firewall.types.sync_state.SyncState",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SyncStates:
    out: SyncStates = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_network_firewall.types.sync_state

        out[key] = capo_network_firewall.types.sync_state._deserialize_aws_json_1_0(
            value
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SyncStates:
    out: SyncStates = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_network_firewall.types.sync_state

        out[key] = capo_network_firewall.types.sync_state._deserialize_cbor(value)
    return out
