"""Generated from Smithy shape ``com.amazonaws.directconnect#ConnectionIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.connection_identifier

ConnectionIdentifierList: TypeAlias = list[
    "capo_direct_connect.types.connection_identifier.ConnectionIdentifier"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectionIdentifierList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConnectionIdentifierList) -> list:
    return list(value)
