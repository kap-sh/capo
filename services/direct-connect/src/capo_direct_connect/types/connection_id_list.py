"""Generated from Smithy shape ``com.amazonaws.directconnect#ConnectionIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.connection_id

ConnectionIdList: TypeAlias = list[
    "capo_direct_connect.types.connection_id.ConnectionId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectionIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConnectionIdList) -> list:
    return list(value)
