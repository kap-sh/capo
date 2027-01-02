"""Generated from Smithy shape ``com.amazonaws.directoryservice#SnapshotIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.snapshot_id

SnapshotIds: TypeAlias = list["capo_directory_service.types.snapshot_id.SnapshotId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotIds) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SnapshotIds) -> list:
    return list(value)
