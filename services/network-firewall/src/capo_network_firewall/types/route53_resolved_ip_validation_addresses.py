"""Generated from Smithy shape ``com.amazonaws.networkfirewall#Route53ResolvedIPValidationAddresses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.address

Route53ResolvedIPValidationAddresses: TypeAlias = list[
    "capo_network_firewall.types.address.Address"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Route53ResolvedIPValidationAddresses) -> list:
    import capo_network_firewall.types.address

    out: list = []
    for item in value:
        out.append(capo_network_firewall.types.address._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> Route53ResolvedIPValidationAddresses:
    import capo_network_firewall.types.address

    out: Route53ResolvedIPValidationAddresses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.address._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Route53ResolvedIPValidationAddresses) -> list:
    import capo_network_firewall.types.address

    out: list = []
    for item in value:
        out.append(capo_network_firewall.types.address._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> Route53ResolvedIPValidationAddresses:
    import capo_network_firewall.types.address

    out: Route53ResolvedIPValidationAddresses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.address._deserialize_cbor(item))
    return out
