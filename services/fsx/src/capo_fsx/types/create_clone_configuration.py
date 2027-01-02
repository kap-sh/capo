"""Generated from Smithy shape ``com.amazonaws.fsx#CreateCloneConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_id
    import capo_fsx.types.volume_id


class CreateCloneConfiguration(TypedDict, closed=True):
    parent_volume_id: NotRequired["capo_fsx.types.volume_id.VolumeId"]
    """<p>Specifies the ID of the volume to clone.</p>"""
    snapshot_id: NotRequired["capo_fsx.types.snapshot_id.SnapshotId"]
    """<p>Specifies the ID of a snapshot of the parent volume to create the clone from. The snapshot's lifecycle state must be <code>AVAILABLE</code>. If you don't specify a snapshot, ONTAP creates a new snapshot of the parent volume and creates the clone from it.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateCloneConfiguration) -> dict:
    out: dict = {}
    if "parent_volume_id" in value:
        out["ParentVolumeId"] = value["parent_volume_id"]
    if "snapshot_id" in value:
        out["SnapshotId"] = value["snapshot_id"]
    return out
