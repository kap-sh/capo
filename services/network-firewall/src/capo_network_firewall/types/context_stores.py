"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ContextStores``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.context_store

ContextStores: TypeAlias = list[
    "capo_network_firewall.types.context_store.ContextStore"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ContextStores:
    import capo_network_firewall.types.context_store

    out: ContextStores = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.context_store._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ContextStores:
    import capo_network_firewall.types.context_store

    out: ContextStores = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.context_store._deserialize_cbor(item))
    return out
