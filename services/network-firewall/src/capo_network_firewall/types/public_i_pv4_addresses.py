"""Generated from Smithy shape ``com.amazonaws.networkfirewall#PublicIPv4Addresses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.i_pv4_address_definition

PublicIPv4Addresses: TypeAlias = list[
    "capo_network_firewall.types.i_pv4_address_definition.IPv4AddressDefinition"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PublicIPv4Addresses:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PublicIPv4Addresses:
    return [item for item in data if item is not None]
