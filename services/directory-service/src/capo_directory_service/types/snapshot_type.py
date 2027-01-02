"""Generated from Smithy shape ``com.amazonaws.directoryservice#SnapshotType``."""

from typing import Literal, TypeAlias, cast

SnapshotType: TypeAlias = Literal[
    "Auto",
    "Manual",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> SnapshotType:
    return cast(SnapshotType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> SnapshotType:
    return cast(SnapshotType, data)
