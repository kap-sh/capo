"""Generated from Smithy shape ``com.amazonaws.networkfirewall#SupportedAvailabilityZones``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.availability_zone
    import capo_network_firewall.types.availability_zone_metadata

SupportedAvailabilityZones: TypeAlias = dict[
    "capo_network_firewall.types.availability_zone.AvailabilityZone",
    "capo_network_firewall.types.availability_zone_metadata.AvailabilityZoneMetadata",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SupportedAvailabilityZones:
    out: SupportedAvailabilityZones = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_network_firewall.types.availability_zone_metadata

        out[key] = (
            capo_network_firewall.types.availability_zone_metadata._deserialize_aws_json_1_0(
                value
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SupportedAvailabilityZones:
    out: SupportedAvailabilityZones = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_network_firewall.types.availability_zone_metadata

        out[key] = (
            capo_network_firewall.types.availability_zone_metadata._deserialize_cbor(
                value
            )
        )
    return out
