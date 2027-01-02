"""Generated from Smithy shape ``com.amazonaws.workspaces#SessionConnectionState``."""

from typing import Literal, TypeAlias, cast

SessionConnectionState: TypeAlias = Literal[
    "CONNECTED",
    "NOT_CONNECTED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> SessionConnectionState:
    return cast(SessionConnectionState, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> SessionConnectionState:
    return cast(SessionConnectionState, data)
