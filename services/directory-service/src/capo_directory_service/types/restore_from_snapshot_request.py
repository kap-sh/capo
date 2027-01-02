"""Generated from Smithy shape ``com.amazonaws.directoryservice#RestoreFromSnapshotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.snapshot_id


class RestoreFromSnapshotRequest(TypedDict, closed=True):
    snapshot_id: "capo_directory_service.types.snapshot_id.SnapshotId"
    """<p>The identifier of the snapshot to restore from.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RestoreFromSnapshotRequest) -> dict:
    out: dict = {}
    out["SnapshotId"] = value["snapshot_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RestoreFromSnapshotRequest) -> dict:
    out: dict = {}
    out["SnapshotId"] = value["snapshot_id"]
    return out
