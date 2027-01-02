"""Generated from Smithy shape ``com.amazonaws.memorydb#DeleteSnapshotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string


class DeleteSnapshotRequest(TypedDict, closed=True):
    snapshot_name: "capo_memorydb.types.string.String"
    """<p>The name of the snapshot to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteSnapshotRequest) -> dict:
    out: dict = {}
    out["SnapshotName"] = value["snapshot_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteSnapshotRequest) -> dict:
    out: dict = {}
    out["SnapshotName"] = value["snapshot_name"]
    return out
