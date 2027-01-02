"""Generated from Smithy shape ``com.amazonaws.mailmanager#Relays``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.relay

Relays: TypeAlias = list["capo_mailmanager.types.relay.Relay"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Relays:
    import capo_mailmanager.types.relay

    out: Relays = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.relay._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Relays:
    import capo_mailmanager.types.relay

    out: Relays = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.relay._deserialize_cbor(item))
    return out
