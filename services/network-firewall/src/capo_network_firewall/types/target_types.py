"""Generated from Smithy shape ``com.amazonaws.networkfirewall#TargetTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.target_type

TargetTypes: TypeAlias = list["capo_network_firewall.types.target_type.TargetType"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TargetTypes) -> list:
    import capo_network_firewall.types.target_type

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.target_type._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> TargetTypes:
    import capo_network_firewall.types.target_type

    out: TargetTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.target_type._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetTypes) -> list:
    import capo_network_firewall.types.target_type

    out: list = []
    for item in value:
        out.append(capo_network_firewall.types.target_type._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> TargetTypes:
    import capo_network_firewall.types.target_type

    out: TargetTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.target_type._deserialize_cbor(item))
    return out
