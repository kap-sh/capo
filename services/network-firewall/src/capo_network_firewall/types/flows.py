"""Generated from Smithy shape ``com.amazonaws.networkfirewall#Flows``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.flow

Flows: TypeAlias = list["capo_network_firewall.types.flow.Flow"]


# --- awsJson1_0 ser/de ---
def deserialize_aws_json_1_0(data: list) -> Flows:
    import capo_network_firewall.types.flow

    out: Flows = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.flow.deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: list) -> Flows:
    import capo_network_firewall.types.flow

    out: Flows = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.flow.deserialize_cbor(item))
    return out
