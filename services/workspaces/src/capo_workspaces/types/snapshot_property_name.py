"""Generated from Smithy shape ``com.amazonaws.workspaces#SnapshotPropertyName``."""

from typing import Literal, TypeAlias, cast

SnapshotPropertyName: TypeAlias = Literal[
    "INSTALLED_APPLICATIONS",
    "PROTOCOL_COMPATIBILITY",
    "FIRMWARE_COMPATIBILITY",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> SnapshotPropertyName:
    return cast(SnapshotPropertyName, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> SnapshotPropertyName:
    return cast(SnapshotPropertyName, data)
