"""Generated from Smithy shape ``com.amazonaws.networkfirewall#AssociationSyncState``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.availability_zone
    import capo_network_firewall.types.az_sync_state

AssociationSyncState: TypeAlias = dict[
    "capo_network_firewall.types.availability_zone.AvailabilityZone",
    "capo_network_firewall.types.az_sync_state.AZSyncState",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AssociationSyncState:
    out: AssociationSyncState = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_network_firewall.types.az_sync_state

        out[key] = capo_network_firewall.types.az_sync_state._deserialize_aws_json_1_0(
            value
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssociationSyncState:
    out: AssociationSyncState = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_network_firewall.types.az_sync_state

        out[key] = capo_network_firewall.types.az_sync_state._deserialize_cbor(value)
    return out
