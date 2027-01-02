"""Generated from Smithy shape ``com.amazonaws.networkfirewall#StatelessActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.collection_member_string

StatelessActions: TypeAlias = list[
    "capo_network_firewall.types.collection_member_string.CollectionMember_String"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StatelessActions) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> StatelessActions:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StatelessActions) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> StatelessActions:
    return [item for item in data if item is not None]
